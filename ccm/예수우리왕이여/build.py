"""예수 우리 왕이여 (Jesus We Enthrone You, Paul Kyle) — 원본 이미지 직접 전사.

원본: originals/예수우리왕이여.jpg (네이버 블로그 zzseulzz, A)
A장조 4/4, 16마디. 코드 DM7은 원본 표기 그대로.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

M = [
    ("A4 4 예 | A4 8 수 | A4 2 우 | A4 2 리", [(0, "A")]),
    ("A4 2 왕 | F#4 1 이 | F#4 1 여 ~ | F#4 12", [(0, "F#m")]),
    ("r 4 | F#4 2 이 | F#4 2 곳 | F#4 4 에 | G#4 2 오 | A4 2 소", [(0, "D")]),
    ("E4 16 서", [(0, "Esus4"), (8, "E7")]),
    ("C#4 2 보 | A4 2 좌 | A4 8 로 | B4 2 주 | A4 2 여", [(0, "F#m")]),
    ("G#4 6 임 | E4 2 하 | C#4 8 사", [(0, "C#m")]),
    ("r 2 | C#5 2 찬 | C#5 2 양 | C#5 2 을 | B4 1 받 | A4 3 아 | F#4 2 주 | A4 2 소", [(0, "DM7"), (8, "Bm")]),
    ("B4 16 서", [(0, "Bm7/E"), (8, "E")]),
    ("r 2 | A4 2 주 | A4 2 님 | A4 2 을 | G#4 6 찬 | A4 2 양", [(0, "D"), (8, "C#m")]),
    ("A4 6 하 | F#4 2 오 | F#4 8 니", [(0, "F#m")]),
    ("r 2 | A4 2 주 | A4 2 님 | C#5 2 을 | B4 3 경 | C#5 1 ~ | C#5 2 | D5 2 배", [(0, "DM7"), (8, "E7")]),
    ("C#5 6 하 | B4 2 오 | A4 8 니", [(0, "A"), (8, "F#m")]),
    ("r 2 | A4 2 왕 | A4 2 이 | C#5 2 신 | B4 3 예 | C#5 1 수 ~ | C#5 2 | D5 2 여", [(0, "DM7"), (8, "E7")]),
    ("C#5 6 오 | B4 2 셔 | A4 4 서 | B4 2 좌 | C#5 2 정", [(0, "A"), (8, "F#m")]),
    ("D5 2 하 | C#5 4 사 | A4 2 다 | D5 3 스 | C#5 1 리 ~ | C#5 2 | A4 2 소", [(0, "D"), (8, "D/E")]),
    ("A4 16 서", [(0, "A")], {"final": True}),
]

if __name__ == "__main__":
    out = Path(__file__).with_name("예수우리왕이여.musicxml")
    out.write_text(build("예수 우리 왕이여", "", 3, M, breaks=[5, 9, 13]), encoding="utf-8")
    print(out)
