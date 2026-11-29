"""기존 .mscz 안의 스타일 값만 바꾼다 (음표·사용자 서식은 그대로).

사용법: uv run --no-project setstyle.py <file.mscz> [이름=값 ...]
  인자 없이 쓰면 enableVerticalSpread=0 (페이지 채우려고 줄 간격 벌리는 기능 끔)
  예) setstyle.py 곡.mscz minSystemDistance=10   # 줄이 겹칠 때 줄 사이 최소 간격(sp) 늘림
"""
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path


def set_style(path, values):
    path = Path(path)
    with zipfile.ZipFile(path) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]
    names = [i.filename for i, _ in items]
    target = next((n for n in names if n.endswith("score_style.mss")), None)
    if target is None:
        sys.exit(f"{path}: score_style.mss 없음")
    tmp = Path(tempfile.mkstemp(suffix=".mscz", dir=path.parent)[1])
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for info, data in items:
            if info.filename == target:
                text = data.decode("utf-8")
                for k, v in values.items():
                    tag = re.compile(rf"<{k}>[^<]*</{k}>")
                    new = f"<{k}>{v}</{k}>"
                    text = tag.sub(new, text) if tag.search(text) else text.replace("</Style>", f"    {new}\n  </Style>")
                data = text.encode("utf-8")
            out.writestr(info, data)
    shutil.move(tmp, path)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    vals = dict(a.split("=", 1) for a in args[1:]) or {"enableVerticalSpread": "0"}
    set_style(args[0], vals)
    print(f"{args[0]}: {vals}")
