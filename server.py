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
import hmac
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
# 예배별 콘티(찬양 순서). 서버의 data/ 폴더에 저장하고 배포(rsync)로 덮어쓰지 않는다
DATA = Path(os.environ.get("SHEET_DATA") or ROOT / "data")
SERVICES = {"sunday": "주일예배", "sunday-pm": "주일오후예배", "wednesday": "수요예배", "friday": "금요기도회"}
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
    # 캐시 이름은 항상 NFC. MuseScore(macOS)가 한글 이름을 NFD로 쓰는 일이 있어, 원본 이름 형태를 따르면
    # 정규화를 구분하는 리눅스 서버에서 캐시를 못 찾고 (MuseScore 없이) 다시 변환하려다 실패한다.
    rel = unicodedata.normalize("NFC", src.relative_to(ROOT).as_posix())
    return CACHE / Path(rel).with_suffix(".musicxml")


def nfc_rename(p: Path) -> Path:
    """p를 NFC 이름으로 바꾼다. macOS(APFS)는 NFC·NFD를 같은 이름으로 보므로 임시 이름을 거친다."""
    target = p.with_name(unicodedata.normalize("NFC", p.name))
    if p.name == target.name:
        return p
    tmp = p.with_name(f".nfc-{os.getpid()}-{threading.get_ident()}")
    os.rename(p, tmp)
    if target.is_dir() and tmp.is_dir():  # 리눅스에서 NFC 폴더가 이미 따로 있으면 내용을 합친다
        for c in tmp.iterdir():
            os.replace(c, target / c.name)
        tmp.rmdir()
    else:
        os.replace(tmp, target)
    return target


def normalize_cache() -> int:
    """.cache/ 안의 NFD 이름을 NFC로 바꾼다 (이전 변환본 정리). 바꾼 개수를 돌려준다."""
    if not CACHE.is_dir():
        return 0
    n = 0
    for root, dirs, files in os.walk(CACHE, topdown=False):
        for name in files + dirs:
            if unicodedata.normalize("NFC", name) != name:
                nfc_rename(Path(root, name))
                n += 1
    return n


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
    for s in srcs:  # MuseScore가 NFD로 만든 이름을 NFC로
        out = cache_path(s)
        for p in (out.parent.iterdir() if out.parent.is_dir() else []):
            if p.name != out.name and unicodedata.normalize("NFC", p.name) == out.name:
                nfc_rename(p)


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


# ───────── 예배 콘티 ─────────
#   data/setlists.json  {"sunday": {"items": [{"song": "ccm/생수의강", "shift": -2}, …], "rev": 3, "updated": "…"}, …}
#   data/password       콘티 수정 비밀번호 (한 줄). 없으면 보기만 되고 수정은 막힌다. 환경변수 SHEET_PASSWORD도 가능

_setlist_lock = threading.Lock()


def edit_password() -> str:
    if pw := os.environ.get("SHEET_PASSWORD"):
        return pw
    f = DATA / "password"
    return f.read_text("utf-8").strip() if f.is_file() else ""


def load_setlists() -> dict:
    f = DATA / "setlists.json"
    try:
        saved = json.loads(f.read_text("utf-8")) if f.is_file() else {}
    except json.JSONDecodeError:
        saved = {}
    return {sid: {"id": sid, "label": label, "items": saved.get(sid, {}).get("items", []),
                  "rev": saved.get(sid, {}).get("rev", 0), "updated": saved.get(sid, {}).get("updated", "")}
            for sid, label in SERVICES.items()}


def save_setlist(sid: str, items: list, rev: int) -> tuple[int, dict]:
    """rev가 서버 것과 다르면(그 사이 다른 사람이 고침) 409와 최신 내용을 돌려준다."""
    from datetime import datetime, timezone
    with _setlist_lock:
        all_ = load_setlists()
        cur = all_[sid]
        if rev != cur["rev"]:
            return 409, cur
        cur.update(items=items, rev=cur["rev"] + 1, updated=datetime.now(timezone.utc).isoformat(timespec="seconds"))
        DATA.mkdir(parents=True, exist_ok=True)
        tmp = DATA / "setlists.json.tmp"
        body = {k: {"items": v["items"], "rev": v["rev"], "updated": v["updated"]} for k, v in all_.items()}
        tmp.write_text(json.dumps(body, ensure_ascii=False, indent=1), "utf-8")
        tmp.replace(DATA / "setlists.json")
        return 200, cur


def clean_items(raw) -> list | None:
    if not isinstance(raw, list) or len(raw) > 50:
        return None
    # 곡 id(폴더 이름)는 나중에 바뀌거나 지워질 수 있으므로 지금 있는지는 확인하지 않는다 (화면에 "없는 곡"으로 표시)
    out = []
    for it in raw:
        if not isinstance(it, dict):
            return None
        song, shift = nfc(str(it.get("song", ""))), it.get("shift", 0)
        if not re.fullmatch(r"(%s)/[^/]{1,200}" % "|".join(CATEGORIES), song):
            return None
        if not isinstance(shift, int) or isinstance(shift, bool) or not -11 <= shift <= 11:
            return None
        out.append({"song": song, "shift": shift})
    return out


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

    def end_headers(self):
        # 정적 파일(index.html·app.js·style.css)은 매번 새로 확인 → 배포 후 옛 html과 새 js가 섞이지 않게
        if not any(line.lower().startswith(b"cache-control:") for line in getattr(self, "_headers_buffer", [])):
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def send_json(self, obj, status: int = 200):
        data = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def authorized(self) -> bool:
        pw = edit_password()
        given = unquote(self.headers.get("X-Edit-Password", ""))  # 한글 비밀번호는 URL 인코딩해서 보낸다
        return bool(pw) and hmac.compare_digest(given.encode(), pw.encode())

    def read_json(self):
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            return None
        if n < 0 or n > 100_000:  # 음수면 read(-1)이 연결이 끊길 때까지 기다린다
            return None
        try:
            return json.loads(self.rfile.read(n) or b"null")
        except (json.JSONDecodeError, UnicodeDecodeError):
            return None

    def do_POST(self):
        path = urlparse(self.path).path
        if path == "/api/auth":  # 비밀번호 확인만
            if not edit_password():
                return self.send_json({"error": "서버에 콘티 수정 비밀번호가 설정돼 있지 않습니다."}, 503)
            return self.send_json({"ok": True}) if self.authorized() else self.send_json({"error": "비밀번호가 틀렸습니다."}, 403)
        self.send_error(404)

    def do_PUT(self):
        path = urlparse(self.path).path
        if not path.startswith("/api/setlists/") or (sid := path.rsplit("/", 1)[1]) not in SERVICES:
            return self.send_error(404)
        if not self.authorized():
            return self.send_json({"error": "비밀번호가 필요합니다."}, 403)
        body = self.read_json()
        items = clean_items(body.get("items")) if isinstance(body, dict) else None
        rev = body.get("rev") if isinstance(body, dict) else None
        if items is None or not isinstance(rev, int):
            return self.send_json({"error": "잘못된 요청입니다."}, 400)
        status, cur = save_setlist(sid, items, rev)
        if status == 409:
            return self.send_json({"error": "그 사이 다른 사람이 이 콘티를 고쳤습니다.", "setlist": cur}, 409)
        return self.send_json({"setlist": cur})

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/setlists":
            return self.send_json({"services": list(load_setlists().values()), "editable": bool(edit_password())})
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
    if n := normalize_cache():
        print(f"[캐시] NFD 이름 {n}개를 NFC로 바꿈", flush=True)
    threading.Thread(target=prebuild, daemon=True).start()
    print(f"악보 서버: http://localhost:{args.port}")
    ThreadingHTTPServer((args.host, args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
