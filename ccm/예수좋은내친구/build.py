"""예수 좋은 내 친구 (My Best Friend, Joel Houston & Marty Sampson) — 원본 이미지 직접 전사.

렌더: bash .claude/skills/sheet-music-musescore/scripts/render.sh output/예수좋은내친구/예수좋은내친구.musicxml \
       output/예수좋은내친구 --style output/예수좋은내친구/style.mss
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

# 절 (1·2절, 도돌이)
M1 = ("r 2 | E4 1 완/구 | E4 1 전/원 | E4 2 한/하 | B3 1 사/신 | B3 1 랑/주 | B3 2 보/나 | C#4 2 여/는 "
      "| C#4 2 주/믿 | B3 1 신/네 ( | A3 1 )")
M2 = "r 2 | E4 1 구/부 | E4 1 세/활 | E4 2 주/하 | B3 1 그/신 | B3 1 분/주 | B3 2 아/나 | C#4 2 나/믿 | C#4 4 요/네"
M3 = ("r 2 | E4 1 그/다 | E4 1 아/시 | E4 2 들/오 | B3 1 우/실 | B3 1 리/왕 | B3 2 에/나 | C#4 2 게/는 "
      "| C#4 2 주/믿 | B3 1 신/네 ( | A3 1 )")
M4 = "r 2 | E4 1 하/그 | E4 1 나/분 | E4 2 님/과 | B3 1 그/영 | B3 1 분/원 | B3 2 아/히 | C#4 2 나/살 | C#4 4 요/리"
M5 = "r 3 | E4 1 그 | E4 1 사 | E4 2 랑 | E4 1 알 ~ | E4 1 | D4 2 기 | C#4 1 에 ~ | C#4 4"
M6 = "r 3 | E4 1 그 | E4 1 아 | E4 2 들 | E4 1 나 ~ | E4 1 | D4 2 는 | C#4 1 믿 ~ | C#4 1 | A3 3 네"
M7 = "r 4 | E4 2 날 ~ | E4 2 | F#4 4 이 | A4 4 끄"
M8 = "C#5 3 소 ( | B4 1 ) | A4 12 서"

# 후렴 (세뇨)
M9 = "A4 4 예 | C#5 4 수 | A4 1 좋 | C#5 2 은 | B4 1 내 ~ | B4 1 | A4 2 친 | B4 1 구 ~"
M10 = "B4 4 | r 3 | A4 1 내 | A4 1 곁 | C#5 3 에 | B4 2 계 | A4 1 시 | A4 1 네 ~"
M11 = "A4 4 | r 4 | A4 2 영 | B4 2 원 | C#5 2 히 | C#5 2 변 ~"
M12 = "C#5 4 | B4 2 치 | A4 2 않 ~ | A4 4 | B4 2 네 ( | A4 2 )"
M15 = "A4 4 | r 4 | A4 2 영 | B4 2 원 | C#5 2 히 | D5 2 변 ~"
M16 = "D5 4 | C#5 2 치 | A4 2 않 ~ | A4 4 | B4 2 네 ( | A4 2 )"
M17 = "D5 4 | C#5 2 치 | A4 2 않 ~ | A4 4 | B4 2 네 ( | A4 2 ) ~"
M18 = "A4 12 | r 4"
REST = "r 8 | r 4 | r 4"

# 옥타브 아래 반복 (2회째 옥타브 위)
LO1 = "r 8 | A3 2 영 | B3 2 원 | C#4 2 히 | C#4 2 변 ~"
LO1b = "A3 4 | r 4 | A3 2 영 | B3 2 원 | C#4 2 히 | C#4 2 변 ~"
LO2 = "C#4 4 | B3 2 치 | A3 2 않 ~ | A3 4 | B3 4 네"
LO4 = "C#4 4 | B3 2 치 | A3 2 않 ~ | A3 4 | B3 2 네 ( | A3 2 ) ~"
LO8 = "C#4 4 | B3 2 치 | A3 2 않 ~ | A3 4 | B3 2 네 ( | A3 2 )"

MEASURES = [
    (M1, [(0, "A"), (12, "E")], {"repeat_start": True}), (M2, [(0, "D")]),
    (M3, [(0, "A"), (12, "E")]), (M4, [(0, "D"), (12, "E")]),
    (M5, [(0, "F#m")]), (M6, [(0, "E")]),
    (M7, [(0, "D2")]), (M8, [], {"repeat_end": True}),
    (M9, [(0, "A")], {"repeat_start": True, "segno": True}), (M10, [(0, "E")]),
    (M11, [(0, "F#m")]), (M12, [(0, "D")]),
    (M9, [(0, "A")]), (M10, [(0, "E")]),
    (M15, [(0, "F#m")]),
    (M16, [(0, "D")], {"ending": (1, "start"), "ending_end": (1, "stop"), "repeat_end": True}),
    (M17, [(0, "D")], {"ending": (2, "start"), "ending_end": (2, "discontinue")}),
    (M18, [(0, "A"), (12, "E")]), (REST, [(0, "D"), (12, "E")]),
    (REST, [(0, "A"), (12, "E")]), (REST, [(0, "D")]),
    (LO1, [(0, "A")], {"repeat_start": True, "text": "(2번째는 한 옥타브 위로)"}), (LO2, [(0, "F#m")]),
    (LO1, [(0, "E")]), (LO4, [(0, "D")]),
    (LO1b, [(0, "A")]), (LO2, [(0, "F#m")]),
    (LO1, [(0, "E")]), (LO8, [(0, "D")], {"repeat_end": True, "ds": "D.S."}),
]

if __name__ == "__main__":
    xml = build("예수 좋은 내 친구", "Houston & Marty Samson", 3, MEASURES,
                subtitle="My Best Friend", breaks=[3, 5, 9, 12, 15, 18, 22, 26], time_symbol="common", spatium=1.75, vmargin=8)
    Path(__file__).with_name("예수좋은내친구.musicxml").write_text(xml, encoding="utf-8")
