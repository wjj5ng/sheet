"""사랑이 오셨네 (Love Came Down, 소망 작사·심형진 작곡, Stonegate Music Christmas Vol. 2) — 원본 이미지 직접 전사.

원본: originals/사랑이오셨네.png (네이버 블로그 zozoanna_, 단선 리드시트 D)
D장조 4/4, Verse 16마디 + Chorus 16마디 = 32마디.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

M = [
    # Verse
    ("r 4 | r 2 | F#4 2 사 | G4 4 랑 | A4 4 이", [(0, "D")], {"rehearsal": "Verse"}),
    ("A4 6 오 | G4 2 셨 | G4 8 네", [(0, "Em7")]),
    ("r 2 | E4 2 어 | E4 2 둠 | E4 2 에 | F#4 4 갇 | G4 2 힌 | G4 2 우", [(0, "A")]),
    ("G4 6 리 | F#4 2 에 | F#4 8 게", [(0, "Dadd2"), (6, "D")]),
    ("r 4 | r 2 | D4 2 빛 | E4 4 으 | F#4 4 로", [(0, "Bm7")]),
    ("F#4 6 오 | E4 2 셨 | E4 8 네", [(0, "Em7")]),
    ("r 2 | C#4 2 온 | C#4 2 세 | C#4 2 상 | D4 4 구 | E4 4 주", [(0, "A")]),
    ("G4 6 나 | F#4 2 셨 | F#4 8 네", [(0, "Dadd2"), (6, "D")]),
    ("r 4 | r 2 | F#4 2 세 | G4 4 상 | A4 4 끝", [(0, "Dmaj7")]),
    ("A4 6 날 | G4 2 까 | G4 8 지", [(0, "Em7")]),
    ("r 2 | E4 2 우 | E4 2 리 | E4 2 와 | F#4 4 함 | G4 4 께", [(0, "A")]),
    ("G4 6 하 | F#4 2 시 | F#4 8 려", [(0, "Dadd2"), (6, "D")]),
    ("r 4 | r 2 | D4 2 사 | E4 4 랑 | F#4 4 이", [(0, "Bm7")]),
    ("F#4 6 오 | E4 2 셨 | E4 8 네", [(0, "Em7")]),
    ("r 2 | C#4 2 온 | C#4 2 세 | C#4 2 상 | D4 4 구 | E4 4 주", [(0, "A")]),
    ("E4 6 나 | D4 2 셨 | D4 8 네", [(0, "Dadd2"), (6, "D")]),
    # Chorus
    ("r 4 | r 2 | D5 2 하 | D5 4 늘 | C#5 4 엔", [(0, "A/D"), (8, "D")], {"rehearsal": "Chorus"}),
    ("B4 6 영 ( | G4 2 ) | G4 8 광", [(0, "Gmaj7")]),
    ("r 4 | r 2 | C#5 2 땅 | D5 4 에 | E5 4 는", [(0, "A")]),
    ("B4 6 평 ( | A4 2 ) | A4 8 화", [(0, "F#m7")]),
    ("r 2 | F#4 2 천 | F#4 2 사 | F#4 2 들 | G4 4 노 | A4 4 래", [(0, "Bm7")]),
    ("A4 6 소 | G4 2 리 | G4 8 가", [(0, "Em7")]),
    ("r 4 | r 2 | B4 2 이 | B4 2 제 | B4 2 나 | B4 2 의 | A4 2 노", [(0, "A")]),
    ("G4 6 래 | F#4 2 되 | A4 8 어", [(0, "Dsus4"), (8, "D")]),
    ("r 4 | r 2 | D5 2 이 | D5 4 땅 | C#5 4 에", [(0, "A/D"), (8, "D")]),
    ("B4 6 외 | B4 2 치 | B4 8 네", [(0, "Gmaj7")]),
    ("r 4 | r 2 | C#5 2 사 | D5 4 랑 | E5 4 이", [(0, "A")]),
    ("B4 6 오 | A4 2 셨 | A4 8 네", [(0, "F#m7")]),
    ("r 2 | F#4 2 우 | F#4 2 리 | F#4 2 와 | G4 4 함 | A4 4 께", [(0, "Bm7")]),
    ("A4 6 하 | G4 2 시 | G4 8 는", [(0, "Em7")]),
    ("r 4 | G4 4 임 | G4 6 마 | E4 2 누", [(0, "A")]),
    ("D4 16 엘", [(0, "D")], {"final": True}),
]

if __name__ == "__main__":
    out = Path(__file__).with_name("사랑이오셨네.musicxml")
    out.write_text(build("사랑이 오셨네", "", 2, M), encoding="utf-8")
    print(out)
