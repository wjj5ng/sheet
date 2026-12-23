"""주님의 영광 나타나셨네 (The Lord has displayed His glory) — 원본 이미지 직접 전사.

David Fellingham, 올네이션스 경배와찬양 역.
Copyright (C) 1986 Thankyou Music. Adm. by CopyCare Korea. (Approved by CopyCare Korea)
원본: originals/주님의영광나타나셨네.jpg (500x769)
G장조, 4/4, 32마디 + 못갖춘마디(1박). 1절.

- 원본처럼 줄 끝이 3박 + 다음 줄 첫머리 1박으로 나뉜 마디(4·8·12·16·20)는 그대로 나눠 적었다.
- 18마디 4박~20마디 3박, 22마디 4박~24마디의 괄호 메아리 대선율은 작은 음표(cue)의 2성부로,
  가사("눈먼자 는- 눈을 뜨며-", "저는자 는- 걷게되리-")는 둘째 가사 줄에 둔다.
  빌더는 단선율이라 build() 결과에 <backup>과 voice 2를 덧붙인다. 원본의 큰 괄호 ( )는 넣지 않았다.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import DIV, build, key_alters, note_xml  # noqa: E402

SHORT = {"short": True}    # 줄 끝에서 나뉜 마디의 앞 3박
REST = {"pickup": True}    # 나뉜 마디의 4박째 (다음 줄 첫머리)

MEASURES = [
    ("D4 4 주", [], REST),  # 못갖춘마디
    # 1줄
    ("G4 6 님 | F#4 2 의 ~ | F#4 4 | G4 4 영", [(0, "G")]),
    ("A4 6 광 | B4 2 나 ~ | B4 4 | C5 4 타", [(0, "D")]),
    ("C5 6 나 | B4 2 셨 | B4 8 네 ~", [(0, "G")]),
    ("B4 12", [], SHORT),
    # 2줄
    ("B4 4 권", [], REST),
    ("B4 6 능 | A4 2 으 ~ | A4 4 | G4 4 로", [(0, "Am7")]),
    ("F#4 6 임 | G4 2 하 ~ | G4 4 | A4 4 셨", []),
    ("F#4 16 네 ~", [(0, "D")]),
    ("F#4 12", [], SHORT),
    # 3줄
    ("D4 4 죽", [], REST),
    ("C5 8 음 | C5 2 에 | B4 4 서 | A4 2 날 ~", [(0, "Am")]),
    ("A4 8 | G4 4 살 | A4 4 리", [(0, "D")]),
    ("B4 8 신 | B4 4 주 | A4 2 성 | G4 2 령 ~", [(0, "B7")]),
    ("G4 12", [(0, "Em")], SHORT),
    # 4줄
    ("B4 4 놀", [], REST),
    ("C5 6 라 | C5 2 우 ~ | C5 4 | B4 4 신", [(0, "Am")]),
    ("A4 8 주 | G4 4 하 | F#4 4 나", [(0, "D")]),
    ("G4 16 님 ~", [(0, "G")]),
    ("G4 12", [], SHORT),
    # 5줄
    ("D4 2 할 | D4 2 렐", [], REST),
    ("G4 4 루 | G4 4 야 | A4 6 주 | G4 2 의", [(0, "Am7")]),
    ("A4 2 나 | B4 4 라 | B4 2 가 ~ | B4 8 ~", [(0, "G")]),
    ("B4 16 ~", []),
    ("B4 12", [], SHORT),
    # 6줄
    ("D4 2 할 | D4 2 렐", [], REST),
    ("G4 4 루 | G4 4 야 | A4 6 임 | G4 2 하", [(0, "Am7")]),
    ("A4 2 소 | B4 4 - | B4 2 서 ~ | B4 8 ~", [(0, "G")]),
    ("B4 16 ~", [(0, "Em")]),
    ("B4 16", [(0, "Bm"), (6, "E7")]),
    # 7줄
    ("C5 4 나 | C5 4 는 | B4 4 선 | C5 2 포 | B4 2 하 ~", [(0, "Am")]),
    ("B4 8 | A4 8 리", [(0, "D")]),
    ("D5 4 만 | D5 4 왕 | C5 4 의 | D5 2 왕 | C5 2 예 ~", [(0, "Bm7")]),
    ("C5 8 | B4 8 수", [(0, "E7")]),
    # 8줄
    ("B4 8 주 | A4 4 의 | B4 4 나", [(0, "Am")]),
    ("C5 4 라 | A4 4 임 | G4 4 하 | F#4 2 시 | G4 2 네 ~", [(0, "D7")]),
    ("G4 16 ~", [(0, "G"), (8, "C")]),
    ("G4 12", [(0, "G")], {"short": True, "final": True}),
]

# 메아리 성부(voice 2): 마디 번호 → (앞의 숨김 쉼표(16분 수), 음표)  — 8분음표 묶음은 MuseScore 자동 (beam을 하나라도 지정하면 주선율 묶음이 풀림)
ECHO = {
    18: ([8, 4], "D4 2 /눈 | D4 2 /먼"),
    19: ([], "F#4 6 /자 | G4 2 /는 ~ | G4 4 | G4 2 /눈 | G4 2 /을"),
    20: ([], "A4 6 /뜨 | B4 2 /며 ~ | B4 4"),
    22: ([8, 4], "D4 2 /저 | D4 2 /는"),
    23: ([], "F#4 6 /자 | G4 2 /는 ~ | G4 8"),
    24: ([], "B4 2 /걷 | D5 2 /게 | B4 2 /되 | E5 2 /리 ~ | E5 8"),
}


def voiced(note, voice, stem=None, cue=False):
    """<note> 하나에 voice·stem 삽입 (MusicXML 요소 순서 유지)"""
    note = re.sub(r"<type>", f'<voice>{voice}</voice><type{" size=\"cue\"" if cue else ""}>', note, count=1)
    add = f"<stem>{stem}</stem>" if stem else ""
    return re.sub(r"(</type>(?:<dot/>)*(?:<accidental>[^<]*</accidental>)?)", lambda m: m[1] + add, note, count=1)


def echo_voice(rests, tokens):
    xml = "".join(f'<note print-object="no"><rest/><duration>{n * DIV // 4}</duration><voice>2</voice>'
                  f'<type>{ {8: "half", 4: "quarter"}[n]}</type></note>' for n in rests)
    total = sum(rests) * DIV // 4
    tie, tup, alters = False, [0], key_alters(1)
    for tok in tokens.split(" | "):
        stem = None if tok.split()[1] == "16" else "down"
        note, tie, dur = note_xml(tok, tie, alters, tup)
        note = note.replace('<tied type="start"/>', '<tied type="start" orientation="under"/>')
        xml += voiced(note, 2, stem, cue=True)
        total += dur
    return xml, total


def add_echo(xml):
    """18~20, 22~24마디에 메아리 성부를 덧붙임 (나뉜 마디의 4박 조각(implicit)은 건드리지 않음)"""
    def measure(m):
        num, body = int(m[1]), m[2]
        if num not in ECHO:
            return m[0]
        echo, total = echo_voice(*ECHO[num])
        main = sum(int(d) for d in re.findall(r"<duration>(\d+)</duration>", body))
        assert main == total, f"measure {num}: echo {total} != melody {main}"
        body = re.sub(r"<note>.*?</note>", lambda n: voiced(n[0], 1), body)
        return f'<measure number="{num}">{body}<backup><duration>{main}</duration></backup>{echo}</measure>'

    return re.sub(r'<measure number="(\d+)">(.*?)</measure>', measure, xml)


if __name__ == "__main__":
    xml = build("주님의 영광 나타나셨네", "", 1, MEASURES,
                breaks=[6, 11, 16, 21, 26, 31, 35])  # 원본 줄 배치 (8줄)
    # 나뉜 마디는 앞 조각만 마디 번호를 세고, 4박 조각(implicit)은 앞 마디 번호를 그대로 쓴다
    num = 0

    def renumber(m):
        global num
        implicit = m.group(1)
        if not implicit:
            num += 1
        return f'<measure number="{num}"{implicit or ""}>'

    xml = re.sub(r'<measure number="\d+"( implicit="yes")?>', renumber, xml)
    Path(__file__).with_name("주님의영광나타나셨네.musicxml").write_text(add_echo(xml), encoding="utf-8")
