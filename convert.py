# /// script
# requires-python = ">=3.10"
# ///
"""서버를 켜지 않고 .mscz를 .cache/의 MusicXML로 변환한다 (배포 전에 실행).

  uv run convert.py               # 변환 안 됐거나 원본이 더 새로운 .mscz만
  uv run convert.py --force       # 전부 다시 변환
  uv run convert.py hymn/001.mscz ccm/생수의강   # 지정한 파일/폴더만

하나라도 실패하면 종료 코드 1.
"""

import argparse
import sys
import time
from pathlib import Path

from server import CATEGORIES, MSCORE, ROOT, cache_path, convert, is_fresh, normalize_cache

BATCH = 40


def collect(targets: list[str]) -> list[Path]:
    roots = [Path(t).resolve() for t in targets] or [ROOT / c for c in CATEGORIES]
    found: list[Path] = []
    for r in roots:
        if r.is_file() and r.suffix.lower() == ".mscz":
            found.append(r)
        elif r.is_dir():
            found += r.rglob("*.mscz")
        else:
            sys.exit(f"[오류] .mscz 파일이나 폴더가 아님: {r}")
    # MuseScore 자동 백업(.mscbackup)은 제외
    return sorted({p for p in found if ".mscbackup" not in p.parts})


def main() -> int:
    ap = argparse.ArgumentParser(description="mscz → .cache/*.musicxml 변환")
    ap.add_argument("targets", nargs="*", help="변환할 .mscz 파일이나 폴더 (생략하면 hymn/, ccm/, choir/ 전체)")
    ap.add_argument("--force", action="store_true", help="최신이어도 다시 변환")
    args = ap.parse_args()

    if not MSCORE:
        print("[오류] MuseScore 4를 찾지 못했습니다 (MSCORE=/경로/mscore 로 지정 가능)", file=sys.stderr)
        return 1

    if n := normalize_cache():
        print(f"[캐시] NFD 이름 {n}개를 NFC로 바꿈")
    srcs = collect(args.targets)
    todo = srcs if args.force else [p for p in srcs if not is_fresh(p)]
    if not todo:
        print(f"변환할 것 없음 (.mscz {len(srcs)}개 모두 최신)")
        return 0

    print(f"[변환] .mscz {len(todo)}개 / 전체 {len(srcs)}개")
    t0 = time.time()
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        if args.force:  # 이전 결과가 남아 성공으로 보이지 않게
            for p in batch:
                cache_path(p).unlink(missing_ok=True)
        convert(batch)
        print(f"[변환] {min(i + BATCH, len(todo))}/{len(todo)}", flush=True)

    failed = [p for p in todo if not is_fresh(p)]
    for p in failed:
        print(f"[실패] {p.relative_to(ROOT)}", file=sys.stderr)
    print(f"[완료] 성공 {len(todo) - len(failed)}, 실패 {len(failed)} ({time.time() - t0:.0f}초)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
