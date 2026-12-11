# /// script
# requires-python = ">=3.10"
# ///
"""악보 웹 서버.

  uv run server.py            # http://localhost:8000
  uv run server.py --port 9000

hymn/, ccm/, choir/ 폴더를 요청마다 스캔하므로 악보를 넣기만 하면 바로 목록에 나타난다.
  <분류>/<아무이름>.mscz | .musicxml               (파일을 바로 넣기)
  <분류>/<곡폴더>/<아무이름>.musicxml | .mscz      (곡 폴더 안의 첫 파일 사용, .mscz 우선)
.mscz(MuseScore)는 MuseScore 4 CLI로 MusicXML로 변환해 .cache/에 보관한다.
제목이 "28장 복의 근원 강림하사"처럼 시작하거나 파일/폴더 이름이 숫자로 시작하면 장 번호로 쓴다.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from functools import lru_cache
from html import unescape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, unquote, urlparse

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
CACHE = ROOT / ".cache"
CATEGORIES = {"hymn": "찬송가", "ccm": "CCM", "choir": "성가대"}
XML_EXT = {".musicxml", ".xml"}
SRC_EXT = XML_EXT | {".mscz"}


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s or "").strip()


# ───────── MuseScore 변환 ─────────

def find_mscore() -> str | None:
    cands = [os.environ.get("MSCORE"), shutil.which("mscore"), shutil.which("mscore4"), shutil.which("musescore"),
             "/Applications/MuseScore 4.app/Contents/MacOS/mscore"]
    return next((c for c in cands if c and Path(c).exists()), None)


MSCORE = find_mscore()
_convert_lock = threading.Lock()


def cache_path(src: Path) -> Path:
    return CACHE / src.relative_to(ROOT).with_suffix(".musicxml")


def is_fresh(src: Path) -> bool:
    out = cache_path(src)
    return out.exists() and out.stat().st_mtime >= src.stat().st_mtime


def convert(srcs: list[Path]) -> None:
    """mscz 여러 개를 MuseScore 한 번 실행으로 변환 (job JSON)."""
    if not MSCORE:
        raise RuntimeError("MuseScore 4가 없어 .mscz를 변환할 수 없습니다 (MSCORE 환경변수로 경로 지정 가능)")
    jobs = []
    for s in srcs:
        cache_path(s).parent.mkdir(parents=True, exist_ok=True)
        jobs.append({"in": str(s), "out": str(cache_path(s))})
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(jobs, f)
    try:
        subprocess.run([MSCORE, "-j", f.name], capture_output=True, timeout=60 + 5 * len(srcs))
    finally:
        os.unlink(f.name)


def musicxml_for(src: Path) -> Path:
    if src.suffix.lower() in XML_EXT:
        return src
    with _convert_lock:
        if not is_fresh(src):
            convert([src])
    out = cache_path(src)
    if not out.exists():
        raise RuntimeError(f"변환 실패: {src.name}")
    return out


def prebuild() -> None:
    """서버 시작 시 백그라운드로 아직 변환 안 된 mscz를 미리 변환."""
    todo = [p for c in CATEGORIES if (ROOT / c).is_dir() for p in (ROOT / c).rglob("*.mscz") if not is_fresh(p)]
    if not todo or not MSCORE:
        return
    print(f"[변환] .mscz {len(todo)}개를 MusicXML로 미리 변환합니다…", flush=True)
    for i in range(0, len(todo), 40):
        batch = [p for p in todo[i:i + 40] if not is_fresh(p)]
        with _convert_lock:
            convert(batch)
        print(f"[변환] {min(i + 40, len(todo))}/{len(todo)}", flush=True)
    print("[변환] 완료", flush=True)


# ───────── 메타데이터 ─────────

def _meta_musicxml(path: Path) -> dict:
    meta = {"title": "", "subtitle": "", "composer": "", "fifths": 0, "minor": False}
    root = ET.parse(path).getroot()
    meta["title"] = root.findtext("work/work-title") or root.findtext("movement-title") or ""
    for credit in root.findall("credit"):
        kind = credit.findtext("credit-type") or ""
        words = " ".join(w.text.strip() for w in credit.findall("credit-words") if w.text).strip()
        if kind in ("title", "subtitle", "composer") and words and not meta[kind].strip():
            meta[kind] = words
    if not meta["composer"]:
        meta["composer"] = root.findtext("identification/creator") or ""
    fifths = root.findtext(".//key/fifths")
    meta["fifths"] = int(fifths) if fifths else 0
    meta["minor"] = (root.findtext(".//key/mode") or "").strip() == "minor"
    return meta


def _meta_mscz(path: Path) -> dict:
    with zipfile.ZipFile(path) as z:
        name = next(n for n in z.namelist() if n.endswith(".mscx") and "/" not in n)
        text = z.read(name).decode("utf-8", "replace")
    tag = lambda k: unescape(m.group(1)) if (m := re.search(rf'<metaTag name="{k}">([^<]*)<', text)) else ""  # noqa: E731
    key = re.search(r"<concertKey>(-?\d+)</concertKey>", text) or re.search(r"<KeySig>.*?<accidental>(-?\d+)<", text, re.S)
    mode = re.search(r"<KeySig>.*?<mode>(\w+)</mode>", text, re.S)
    return {
        "title": tag("workTitle") or tag("movementTitle"),
        "subtitle": tag("subtitle"),
        "composer": " · ".join(dict.fromkeys(x for x in (tag("poet") or tag("lyricist"), tag("composer")) if x)),
        "fifths": int(key.group(1)) if key else 0,
        "minor": bool(mode and mode.group(1) == "minor"),
    }


@lru_cache(maxsize=4096)
def read_meta(path: str, mtime: float) -> dict:  # mtime: 파일이 바뀌면 캐시 무효화
    p = Path(path)
    try:
        meta = _meta_mscz(p) if p.suffix.lower() == ".mscz" else _meta_musicxml(p)
    except Exception:  # 깨진 파일은 이름만으로 표시
        meta = {"title": "", "subtitle": "", "composer": "", "fifths": 0, "minor": False}
    return {k: nfc(v) if isinstance(v, str) else v for k, v in meta.items()}


def pick_source(entry: Path) -> tuple[Path, str] | None:
    if entry.is_dir():
        files = sorted(p for p in entry.iterdir() if p.suffix.lower() in SRC_EXT)
        files.sort(key=lambda p: p.suffix.lower() != ".mscz")  # mscz 우선 (스타일·MuseScore 수정 반영)
        return (files[0], entry.name) if files else None
    if entry.suffix.lower() in SRC_EXT:
        return entry, entry.stem
    return None


def scan() -> list[dict]:
    songs = []
    for cat, label in CATEGORIES.items():
        base = ROOT / cat
        if not base.is_dir():
            continue
        for entry in sorted(base.iterdir()):
            if entry.name.startswith(".") or not (picked := pick_source(entry)):
                continue
            src, name = picked
            name = nfc(name)
            meta = read_meta(str(src), src.stat().st_mtime)
            title, number = meta["title"], None
            if m := re.match(r"^(\d+)\s*장\s*(.*)$", title):  # "28장 복의 근원 강림하사"
                number, title = int(m.group(1)), m.group(2)
            if m := re.match(r"^(\d+)[\s._-]*(.*)$", name):  # "028_복의근원" / "028"
                number = number or int(m.group(1))
                title = title or m.group(2)
            songs.append({
                "id": f"{cat}/{name}",
                "category": cat,
                "categoryLabel": label,
                "number": number,
                "title": title or name,
                "subtitle": meta["subtitle"],
                "composer": meta["composer"],
                "fifths": meta["fifths"],
                "minor": meta["minor"],
                "xml": "/score/" + quote(src.relative_to(ROOT).as_posix()),
            })
    return songs


# ───────── HTTP ─────────

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def send_bytes(self, data: bytes, ctype: str, cache: str = "no-cache"):
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", cache)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/songs":
            body = json.dumps(scan(), ensure_ascii=False).encode()
            return self.send_bytes(body, "application/json; charset=utf-8", "no-store")
        if path.startswith("/score/"):
            src = (ROOT / unquote(path[len("/score/"):])).resolve()
            allowed = any(src.is_relative_to(ROOT / c) for c in CATEGORIES)
            if not allowed or not src.is_file() or src.suffix.lower() not in SRC_EXT:
                return self.send_error(404)
            try:
                xml = musicxml_for(src)
            except Exception as e:  # noqa: BLE001
                return self.send_error(500, str(e))
            return self.send_bytes(xml.read_bytes(), "application/xml; charset=utf-8")
        super().do_GET()

    def log_message(self, format, *args):  # noqa: A002  # 정적 파일 로그는 생략
        if "/api/" in self.path or self.command != "GET":
            super().log_message(format, *args)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="0.0.0.0", help="0.0.0.0 = 같은 네트워크의 휴대폰에서도 접속 가능")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    if not MSCORE:
        print("[경고] MuseScore 4를 찾지 못했습니다. .cache/에 미리 변환돼 있지 않은 .mscz 악보는 열리지 않습니다.")
    threading.Thread(target=prebuild, daemon=True).start()
    print(f"악보 서버: http://localhost:{args.port}")
    ThreadingHTTPServer((args.host, args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
