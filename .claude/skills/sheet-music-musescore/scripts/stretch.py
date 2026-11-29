"""MuseScore .mscz의 특정 마디 폭을 늘린다 (Format > Stretch 와 동일, <stretch> 값).

용도: 온음표 위 여러 코드, 짧은 음표에 몰린 코드처럼 코드 글자끼리 가로로 부딪히는 마디.
MuseScore는 코드 글자 폭을 가로 간격에 반영하지 않아, 부딪힌 코드를 위로 올리고
같은 줄 코드를 모두 그 높이에 맞춰 악보에서 멀어진다 → 그 마디만 넓혀 해결.

사용법: uv run --no-project stretch.py <file.mscz> "16=2.2,30=1.6"
  번호 = 악보에 표시되는 마디 번호 (못갖춘마디가 있으면 그 다음 마디가 1)
"""
import re
import sys
import zipfile
from pathlib import Path


def apply(mscz, spec):
    targets = {int(k): float(v) for k, v in (p.split("=") for p in spec.split(",") if p)}
    src = Path(mscz)
    with zipfile.ZipFile(src) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]
    out = []
    for info, data in items:
        if info.filename.endswith(".mscx"):
            s = data.decode("utf-8")
            parts = re.split(r"(<Measure[ >])", s)
            pickup = parts[1] == "<Measure " and 'len="' in parts[2][:40]  # 첫 마디가 못갖춘마디
            num, buf = (-1 if pickup else 0), [parts[0]]
            for k in range(1, len(parts), 2):
                num += 1
                body = parts[k + 1]
                if num in targets:
                    body = re.sub(r"<stretch>[^<]*</stretch>\s*", "", body, count=1)
                    body = re.sub(r"(<eid>[^<]*</eid>)", rf"\1\n        <stretch>{targets[num]}</stretch>",
                                  body, count=1)
                buf += [parts[k], body]
            data = "".join(buf).encode("utf-8")
        out.append((info, data))
    with zipfile.ZipFile(src, "w", zipfile.ZIP_DEFLATED) as z:
        for info, data in out:
            z.writestr(info, data)


if __name__ == "__main__":
    apply(sys.argv[1], sys.argv[2])
