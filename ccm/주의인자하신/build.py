"""주의 인자하신 (그 사랑이) — 박기범 작사, 이지음 작곡. 20261129.pdf 5쪽 직접 전사.
원본은 같은 곡을 두 번 실음(두 번째에 "3번반복" 표시) — 두 사본 동일, 한 번만 전사.
원본은 줄바꿈이 마디 중간(못갖춘 C음·후렴 첫 "결국내")에서 일어나지만 여기선 표준 마디로 정리.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

M0 = "C4 1 주/(변) | C4 1 의/"
M1 = "F4 2 인/함 | G4 2 자/이 | A4 2 하/없 | G4 2 신/는 ~ | G4 8"
M2 = "F4 2 그/주 | G4 2 사/임 | F4 2 랑/재 | E4 2 이/가 ~ | E4 4 | r 2 | E4 2 내/내"
M3 = "F4 2 생/근 | D4 2 명/심 | D4 2 보/보 | F4 2 다/다 | F4 4 나/가 | D4 4 으/깝"
M4 = "C4 12 며/고 | r 2 | C4 2 위/주"
M5 = "F4 2 로/님 | G4 2 하/흘 | A4 2 시/리 | G4 2 는/신 ~ | G4 8"
M6 = "F4 2 주/그 | G4 2 손/보 | F4 2 길/혈 | E4 2 은/은 ~ | E4 4 | r 2 | E4 2 내/내"
M7 = "F4 2 눈/상 | D4 2 물/처 | D4 2 보/보 | F4 2 다/다 | A4 4 귀/진 | G4 4 하/하"
M8 = "F4 12 다/ | r 2 | C4 2 변/"          # 1st ending
M9 = "F4 8 /다 | r 2 | F4 2 결 | F4 2 국 | G4 2 내"   # 2nd ending + 후렴 첫 음
M10 = "A4 4 주 | G4 4 님 | D4 4 과 | F4 2 함 | G4 2 께"
M11 = "G4 4 사 | F4 4 는 | C4 8 것"
M12 = "F4 2 나 | D4 2 의 | D4 2 영 | F4 2 원 | F4 4 한 | D4 4 소"
M13 = "C4 8 원 | r 2 | F4 2 주 | F4 2 의 | G4 2 아"
M14 = "A4 4 름 | G4 4 다 | D4 4 움 | F4 2 안 | G4 2 에"
M15 = M11
M16 = "F4 2 나 | D4 2 의 | F4 2 영 | A4 2 원 | G4 6 한 | F4 2 기"
M17 = "F4 12 쁨 | r 2"

MEASURES = [
    (M0, [], {"pickup": True}),
    (M1, [(0, "F"), (8, "C/E")], {"repeat_start": True}), (M2, [(0, "Dm7"), (8, "A7")]),
    (M3, [(0, "Bb"), (8, "Gm7")]), (M4, [(0, "C")]),
    (M5, [(0, "F"), (8, "C/E")]), (M6, [(0, "Dm7"), (8, "A7")]),
    (M7, [(0, "Bb"), (8, "BbM7/C"), (12, "C")]),
    (M8, [(0, "F")], {"ending": (1, "start"), "ending_end": (1, "stop"), "repeat_end": True}),
    (M9, [(0, "F")], {"ending": (2, "start"), "ending_end": (2, "discontinue")}),
    (M10, [(0, "BbM7")]), (M11, [(0, "F2/A")]),
    (M12, [(0, "Gm7"), (8, "Gm7/C")]), (M13, [(0, "F")]),
    (M14, [(0, "BbM7")]), (M15, [(0, "F2/A")]),
    (M16, [(0, "Gm7"), (8, "Bb/C")]), (M17, [(0, "F")], {"short": True, "final": True}),
]

if __name__ == "__main__":
    xml = build("주의 인자하신", "박기범 작사 / 이지음 작곡", -1, MEASURES, subtitle="(그 사랑이)",
                breaks=[6, 11, 15])
    Path(__file__).with_name("주의인자하신.musicxml").write_text(xml, encoding="utf-8")
