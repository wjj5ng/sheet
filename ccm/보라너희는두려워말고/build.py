"""보라 너희는 두려워 말고 (뜨인돌 이연수) — G key, J.SKY 채보(jskyscore.tistory.com) 이미지 직접 전사.

원본은 줄 첫머리 못갖춘마디를 별도 마디로 그렸으나, 여기선 표준 4/4로 앞 마디 끝에 붙임.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

# Verse
M0 = "B3 2 보"
M1 = "D4 8 라 | r 2 | B3 2 너 | B3 2 희 | C4 2 는"
M2 = "D4 2 두 | D4 2 려 | D4 2 워 | E4 1 말 | D4 1 고 ~ | D4 6 | B3 2 보"
M3 = "C4 8 라 | r 2 | C4 2 너 | D4 2 희 | E4 2 를"
M4 = "E4 2 인 | D4 2 도 | D4 2 한 | B3 1 나 | D4 1 를 ~ | D4 6 | B3 2 보"
M5 = M1
M6 = "D4 2 지 | D4 2 치 | D4 2 지 | E4 1 말 | D4 1 고 ~ | D4 6 | B3 2 보"
M7 = M3
M8 = "E4 2 구 | D4 2 원 | D4 2 한 | E4 1 나 | F#4 1 를 ~ | F#4 6 | F#4 2 너"
# Pre-Chorus
M9 = "G4 2 희 | G4 4 를 | F#4 2 치 | G4 4 던 | G4 2 적 | A4 2 은"
M10 = "B4 2 어 | A4 2 디 | A4 2 있 | E4 1 느 | A4 1 냐 ~ | A4 4 | B4 2 너 | C5 2 희"
M11 = "B4 2 를 | B4 2 억 | B4 2 누 | F#4 1 르 | G4 1 던 ~ | G4 2 | G4 2 원 | A4 1 수 | B4 3 는"
M12 = "C5 2 어 | C5 2 디 | C5 2 있 | B4 1 느 | D5 1 냐 ~"  # 2/4
M12b = "D5 12 | r 2 | D4 2 보"  # 다시 4/4
# Chorus
M13 = "G4 8 라 | r 2 | G4 2 하 | A4 2 나 | G4 2 님"
M14 = "D5 2 구 | D5 1 원 | D5 1 을 ~ | D5 8 | r 2 | F#4 2 보"
M15 = M13
M16 = "D5 2 능 | D5 1 력 | D5 1 을 ~ | D5 4 | r 2 | B4 2 너 | C5 2 희 | D5 2 를"
M17 = "D5 4 위 | C5 4 해 | E4 6 서 | E4 2 싸"
M18 = "D5 4 우 | C5 2 시 | C5 2 는 ~ | C5 4 | B4 2 주 | A4 2 의"
M19 = "B4 8 손 | A4 6 을 | E4 2 보"
M20 = "A4 12 라 | r 2 | D4 2 보"
M21 = "B4 8 손 | A4 6 을 | G4 2 보"
M22 = "G4 12 라 | r 2"

MEASURES = [
    (M0, [], {"pickup": True}),
    (M1, [(0, "G")]), (M2, [(0, "Bm7")]), (M3, [(0, "C")]), (M4, [(0, "Dsus4"), (8, "D7")]),
    (M5, [(0, "G")]), (M6, [(0, "Bm7")]), (M7, [(0, "C")]), (M8, [(0, "Dsus4"), (8, "D7")]),
    (M9, [(0, "C"), (8, "G/B")]), (M10, [(0, "Am9"), (8, "D7")]),
    (M11, [(0, "Bm7"), (8, "Em7")]), (M12, [(0, "C")], {"time": (2, 4)}),
    (M12b, [(0, "D7")], {"time": (4, 4)}),
    (M13, [(0, "G2")], {"repeat_start": True}), (M14, [(0, "Bm7")]), (M15, [(0, "Em")]),
    (M16, [(0, "Dm"), (8, "G7")]),
    (M17, [(0, "Cadd9"), (8, "C")]), (M18, [(0, "Cm/Eb")]),
    (M19, [(0, "Em"), (8, "A7")], {"ending": (1, "start")}),
    (M20, [(0, "Am"), (4, "Bm"), (8, "C"), (12, "D7")], {"ending_end": (1, "stop"), "repeat_end": True}),
    (M21, [(0, "Am"), (8, "D7")], {"ending": (2, "start"), "ending_end": (2, "discontinue")}),
    (M22, [(0, "G")], {"final": True, "short": True}),
]



if __name__ == "__main__":
    xml = build("보라 너희는 두려워 말고", "뜨인돌 이연수", 1, MEASURES, breaks=[6, 10, 14, 19])
    Path(__file__).with_name("보라너희는두려워말고.musicxml").write_text(xml, encoding="utf-8")
