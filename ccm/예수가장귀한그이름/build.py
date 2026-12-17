"""예수 가장 귀한 그 이름 (The Sweetest Name Of All, Tommy Coomes 작곡) — 원본 이미지 직접 전사.

원본: originals/예수가장귀한그이름.png (네이버 블로그 zzseulzz)
E장조 4/4, 1~3절, 9마디(4마디의 끝과 5마디 못갖춘마디가 합쳐 한 마디).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

M = [
    ("G#4 4 예/예/예 | G#4 8 수/수/수 | G#4 2 가/찬/왕 | B4 2 장/양/의", [(0, "E")]),
    ("B4 2 귀/하/왕 | A4 1 한/기/이 | A4 1 그/원/되 ~ | A4 2 | G#4 2 이/하/신 | A4 8 름/네/주", [(0, "F#m")]),
    ("F#4 4 예/예/예 | F#4 4 수/수/수 ~ | F#4 2 | F#4 2 언/처/당 | G#4 1 제/음/신 | A4 3 나/과/의", [(0, "B7")]),
    ("A4 2 기/나/끝 | G#4 1 도/중/없 | G#4 1 들/되/는 ~ | G#4 2 | F#4 2 으/시/사 | G#4 6 사/는/랑", [(0, "E"), (6, "G#m/D#")], {"short": True}),
    ("F#4 2 오/오/오", [], {"short": True}),
    ("E4 4 예/예/예 | E4 4 수/수/수 ~ | E4 2 | E4 2 나/날/목 | F#4 1 의/위/소 | G#4 3 손/해/리", [(0, "C#m7")]),
    ("G#4 2 잡/고/높 | F#4 2 아/통/여 | F#4 2 주/당/찬 | G#4 2 시/하/양 | C#4 4 는/신/해 | F#4 3 가/가/가 | E4 1 장/장/장", [(0, "F#m")]),
    ("D#4 2 귀/귀/귀 | D#4 2 한/한/한 | r 4 | D#4 2 귀/귀/귀 | E4 1 한/한/한 | F#4 1 그/그/그 ~ | F#4 2 | D#4 2 이/이/이", [(0, "B7")]),
    ("E4 16 름/름/름", [(0, "E")], {"final": True}),
]

if __name__ == "__main__":
    out = Path(__file__).with_name("예수가장귀한그이름.musicxml")
    out.write_text(build("예수 가장 귀한 그 이름", "", 4, M, breaks=[5]), encoding="utf-8")
    print(out)
