"""고개 들어 주를 맞이해 (Steve Fry) — 원본 이미지 직접 전사.

원본: originals/고개들어주를맞이해.jpg (https://blog.naver.com/zzseulzz)
A장조, 4/4, 16마디, 2절. 반복 기호 없음.
m7~8은 2성부: voice 1 = 지속음 E4 온음표(붙임줄), voice 2 = 1절 괄호 메아리(찬양 주님께 영광) 선율.
2절은 지속음을 "찬 - - 양"으로 부르며, 원본처럼 2절 가사는 메아리 선율 음표 아래에 둔다.
빌더는 단선율이라 지속음 성부는 build() 결과에 <backup>으로 덧붙인다.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

M = [
    ("A4 8 고/입 | G#4 4 개/을 | A4 4 들/모", [(0, "A"), (8, "AM7"), (12, "A7")]),
    ("F#4 16 어/아", [(0, "D")]),
    ("G#4 6 주/주 | G#4 2 를/를 | A4 4 맞/찬 | B4 4 이/미", [(0, "E7")]),
    ("E4 16 해/해", [(0, "A"), (8, "E7")]),
    ("A4 6 엎/새 | A4 2 드/노 | B4 4 리/래 | C#5 4 어/로", [(0, "A"), (8, "AM7"), (12, "A7")]),
    ("F#4 6 경/감 | F#4 2 배/사 | G#4 4 하/하 | A4 4 며/며", [(0, "D")]),
    ("E4 6 찬(찬/찬 | E4 2 양/ | E4 2 주/- | F#4 2 님/ | A4 2 께/- | F#4 2 영/ (", [(0, "Eadd2")]),
    ("B4 16 광)양/양 )", [(0, "E7")]),
    ("A4 4 왕/주 | A4 4 의/의 | G#4 4 위/사 | A4 4 엄/랑", [(0, "A"), (8, "AM7"), (12, "A7")]),
    ("F#4 16 을/과", [(0, "Dadd2"), (8, "D")]),
    ("G#4 6 신/구 | G#4 2 령/원 | A4 4 과/의 | B4 4 진/은", [(0, "E7")]),
    ("E4 8 정/혜 | E4 8 한/를", [(0, "A"), (8, "E7/G#")]),
    ("A4 6 찬/감 | A4 2 양/사 | B4 4 으/함 | C#5 4 로/과", [(0, "F#m"), (8, "F#m/E")]),
    ("F#4 6 영/기 | F#4 2 광/쁨 | G#4 4 돌/으 | A4 4 려/로", [(0, "D"), (8, "A/C#")]),
    ("D5 4 만/영 | C#5 4 왕/광 | B4 6 의/돌 | A4 2 왕/리", [(0, "Bm7"), (8, "E7")]),
    ("A4 16 께/세", [(0, "A")], {"final": True}),
]

# 지속음 성부: 마디 번호 → 붙임줄 종류 (E4 온음표)
SUSTAIN = {7: "start", 8: "stop"}


def add_sustain(xml):
    def repl(match):
        num = int(match.group(1))
        body = match.group(2)
        kind = SUSTAIN.get(num)
        if not kind:
            return match.group(0)
        # 원본 배치(온음표 왼쪽, 점4분음표 오른쪽이라 점이 보임)를 위해 지속음을 voice 1, 메아리 선율을 voice 2로 둔다.
        # 기둥·붙임줄·이음줄 방향은 원본대로 직접 지정.
        if num == 7:
            stems = iter(["down"] + ["up"] * 5)
            beams = iter(["", "", "begin", "end", "begin", "end"])  # 원본: 8분음표 2개씩 묶음

            def mark(m):
                beam = next(beams)
                return m.group(1) + f"<stem>{next(stems)}</stem>" + (f'<beam number="1">{beam}</beam>' if beam else "")

            body = re.sub(r"(<type>[a-z0-9]+</type>(?:<dot/>)*)", mark, body)
        body = body.replace("<type>", "<voice>2</voice><type>").replace("<slur ", '<slur placement="above" ')
        note = ("<note><pitch><step>E</step><octave>4</octave></pitch><duration>48</duration>"
                f'<tie type="{kind}"/><voice>1</voice><type>whole</type>'
                f'<notations><tied type="{kind}" orientation="under"/></notations></note>'
                "<backup><duration>48</duration></backup>")
        start = body.find("<harmony>")  # 코드 기호·음표 앞 (print/attributes 뒤)
        body = body[:start] + note + body[start:]
        return f'<measure number="{num}">{body}</measure>'

    return re.sub(r'<measure number="(\d+)">(.*?)</measure>', repl, xml, flags=re.S)


if __name__ == "__main__":
    out = Path(__file__).with_name("고개들어주를맞이해.musicxml")
    out.write_text(add_sustain(build("고개 들어 주를 맞이해", "", 3, M)), encoding="utf-8")
    print(out)
