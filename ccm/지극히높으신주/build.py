"""지극히 높으신 주 — 원본 이미지 직접 전사.

원본: originals/지극히높으신주.png
조·박자·마디 수: E장조, 4/4 (16·26마디 2/4), 28마디. 4절 (19마디부터 후렴 1절).

- 1~4마디 전주는 원본이 피아노 대보표: 윗 오선 선율만 옮기고 낮은음자리표(E 옥타브 온음, 1-2·3-4마디 붙임줄)는 뺌.
- 17·27마디는 원본대로 두 성부(지속음 + 간주 선율).
- 5·8·11·14마디(못갖춘 3/16)와 7·10·13·28마디(13/16)는 원본 마디 나눔 그대로.
- 28마디 끝 B3는 원본대로 16분음표.
- 붙임줄로 이어진 뒷음의 "-"는 저장소 표기 규칙대로 비움 (22마디 "님"은 원본대로 뒷음에 둠).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import DIV, build, key_alters, note_xml  # noqa: E402


def v(*s):
    """4절 가사"""
    return "/".join(s)


D = v("-", "-", "-", "-")  # 원본에 네 절 모두 "-"
PICK = lambda a, b, c: f"E4 1 {a} | F4 1 {b} | G4 1 {c} ~"  # noqa: E731

INTRO1 = "r 2 | E4 2 | E4 2 | B3 2 | B3 2 | F4 2 | F4 2 | G4 2"
INTRO2 = "A4 4 | G4 4 | E4 4 | B3 4"

M5 = PICK(v("소", "주", "부", "주"), v("망", "-", "활", "가"), v("없", "가", "하", "세"))
M6 = (f"G4 2 | E4 1 {v('고','지','신','우')} | E4 1 {v('빛','으','그','신')} ~ | E4 1 | A4 2 {v('도','신','아','교')} | "
      f"A4 1 {v('없','모','침','회')} ~ | A4 1 | C4 3 {v('는','든','-','-')} | A4 2 {v('어','세','닫','성')} | "
      f"G4 1 {v('두','상','힌','령')} | F4 1 {v('운','을','무','이')} ~")
M7 = (f"F4 2 | E4 1 {v('-','구','덤','이')} | E4 1 {v('세','원','열','끄')} ~ | E4 1 | G4 2 {v('상','하','리','시')} | "
      f"G4 1 {v('에','려','고','네')} ~ | G4 4 | r 1")
M8 = PICK(v("하", "영", "죽", "영"), v("나", "광", "임", "원"), v("님", "의", "당", "한"))
M9 = (f"G4 2 | E4 1 {v('이','주','한','주')} | E4 1 {v('사','예','어','의')} ~ | E4 1 | A4 2 {v('랑','수','린','복')} | "
      f"A4 1 {v('하','님','양','음')} ~ | A4 1 | C4 3 {v('사','이','-','-')} | A4 2 {v('우','죽','죽','무')} | "
      f"G4 1 {v('리','음','음','너')} | F4 1 {v('에','을','을','지')} ~")
M10 = (f"F4 2 | E4 1 {v('게','택','이','지')} | E4 1 {v('오','하','기','않')} ~ | E4 1 | D4 2 {v('셨','셨','셨','으')} | "
       f"E4 1 {v('네','네','네','리')} ~ | E4 4 | r 1")
M11 = PICK(v("예", "그", "생", "주"), v("언", "-", "명", "의"), v("하", "고", "의", "보"))
M12 = (f"G4 2 | E4 1 {v('신','통','길','혈')} | E4 1 {v('약','속','되','로')} ~ | E4 1 | A4 2 {v('속','에','시','인')} | "
       f"A4 1 {v('대','서','는','헤')} ~ | A4 1 | C4 3 {v('로','도','-','-')} | A4 2 {v('말','주','그','나')} | "
       f"G4 1 {v('씀','의','리','는')} | F4 1 {v('이','뜻','스','자')} ~")
M13 = (f"F4 2 | E4 1 {v('육','기','도','유')} | E4 1 {v('신','억','를','케')} ~ | E4 1 | G4 2 {v('되','하','통','됐')} | "
       f"G4 1 {v('어','사','해','네')} ~ | G4 4 | r 1")
M14 = PICK(v("하", "길", "아", "예"), v("늘", "을", "버", "수"), v("영", "잃", "지", "의"))
M15 = (f"G4 2 | E4 1 {v('광','은','께','사')} | E4 1 {v('버','우','오','랑')} ~ | E4 1 | A4 2 {v('리','릴','는','으')} | "
       f"A4 1 {v('시','위','자','로')} ~ | A4 1 | C4 3 {v('고','해','-','-')} | A4 2 {v('이','십','모','새')} | "
       f"G4 1 {v('땅','자','두','생')} | F4 1 {v('으','가','회','명')} ~")
M16 = (f"F4 2 | E4 1 {v('로','를','복','을')} | E4 1 {v('오','지','되','얻')} ~ | E4 1 | D4 2 {v('셨','셨','리','었')} | "
       f"E4 1 {v('네','네','라','네')} ~")
M17 = "E4 16"                                  # 2성부(간주)는 아래 SECOND
M18 = INTRO2
M19 = "B4 4 찬 | A4 4 양 | G4 4 하 | E4 4 세"
M20 = "B4 4 우 | A4 4 리 | A4 8 주"
M21 = "B4 4 삼 | A4 4 위 | G4 4 일 | E4 4 체"
M22 = "G4 4 하 | G4 3 나 | F4 1 - ~ | F4 8 님"
M23 = "B4 4 지 | A4 4 극 | G4 4 히 | E4 4 높"
M24 = "D5 4 으 | E5 4 신 | A4 8 주"
M25 = "G4 4 영 | G4 4 원 | G4 2 토 | F4 2 록 | E4 2 찬 | G4 2 양"
M26 = "F4 4 합 ~ | F4 2 | E4 2 니"
M27 = "E4 12 다 | r 4"                          # 2성부(간주)는 아래 SECOND
M28 = "A4 4 | G4 4 | E4 4 | B3 1"

MEASURES = [
    (INTRO1, [(0, "E")]), (INTRO2, []), (INTRO1, [(0, "E")]), (INTRO2, []),
    (M5, [], {"short": True}), (M6, [(0, "E/G#"), (8, "A(add2)")]), (M7, [(0, "B"), (8, "E")], {"short": True}),
    (M8, [], {"short": True}), (M9, [(0, "E/G#"), (8, "A(add2)")]), (M10, [(0, "B"), (8, "E")], {"short": True}),
    (M11, [], {"short": True}), (M12, [(0, "E/G#"), (8, "A(add2)")]), (M13, [(0, "B"), (8, "E")], {"short": True}),
    (M14, [], {"short": True}), (M15, [(0, "E/G#"), (8, "A(add2)")]), (M16, [(0, "B")], {"time": (2, 4)}),
    (M17, [(0, "E")], {"time": (4, 4)}), (M18, []),
    (M19, [(0, "E(add2)")]), (M20, [(0, "A(add2)")]), (M21, [(0, "C#m")]), (M22, [(0, "Bsus4"), (8, "B")]),
    (M23, [(0, "E(add2)")]), (M24, [(0, "A(add2)")]), (M25, [(0, "C#m"), (8, "A")]),
    (M26, [(0, "B")], {"time": (2, 4)}), (M27, [(0, "E")], {"time": (4, 4)}),
    (M28, [], {"short": True, "final": True}),
]

SECOND = "r 2 | E4 2 | E4 2 | B3 2 | B3 2 | F4 2 | F4 2 | G4 2"  # 17·27마디 2성부
def insert(note, voice, stem=None):
    """<note> 하나에 voice·stem 삽입 (MusicXML 요소 순서 유지)"""
    note = re.sub(r"(<type>)", rf"<voice>{voice}</voice>\1", note, count=1)
    add = f"<stem>{stem}</stem>" if stem else ""
    return re.sub(r"(<type>[^<]*</type>(?:<dot/>)*(?:<accidental>[^<]*</accidental>)?)", lambda m: m[1] + add,
                  note, count=1)


def each_note(body, fn):
    count = iter(range(100))
    return re.sub(r"<note>.*?</note>", lambda m: fn(next(count), m[0]), body)


def interlude():
    """17·27마디 간주 선율 (voice 1: 8분쉼표가 위, 꼬리가 위로 가도록)"""
    alters = key_alters(4)
    return "".join(insert(note_xml(t, False, alters, [0])[0], 1, None if t.startswith("r") else "up")
                   for t in SECOND.split(" | "))


def patch(xml):
    """17·27마디를 두 성부로: voice 1 = 간주 선율, voice 2 = 지속음(17: 온음표, 27: 점2분 "다" + 4분쉼표)"""
    def measure(m):
        head, num, body = m[1], int(m[2]), m[3]
        if num in (17, 27):
            start = body.index("<note>")
            end = body.rindex("</note>") + len("</note>")
            held = each_note(body[start:end], lambda i, n: insert(n, 2))
            body = body[:start] + interlude() + f"<backup><duration>{4 * DIV}</duration></backup>" + held + body[end:]
        return f"{head}{body}</measure>"

    return re.sub(r'(<measure number="(\d+)"[^>]*>)(.*?)</measure>', measure, xml)


if __name__ == "__main__":
    xml = build("지극히 높으신 주", "", 4, MEASURES, breaks=[5, 8, 11, 14, 19, 23], dash=False, spatium=1.6)
    Path(__file__).with_name("지극히높으신주.musicxml").write_text(patch(xml), encoding="utf-8")
