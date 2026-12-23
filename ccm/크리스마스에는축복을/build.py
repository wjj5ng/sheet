"""크리스마스에는 축복을 — 원본 이미지 직접 전사.

원본: originals/크리스마스에는축복을.jpg (464x639)
F장조, 4/4, 32마디, 1절. 24마디 끝 D.C. 원본 줄 배치(줄당 4마디) 그대로.
원본에 마침줄·작곡가 표기 없음(이미지가 32마디에서 끝남).
원본 표기 유지: 1마디 가사 "크리"(3·25·27마디는 "크리스"), 코드 FM·CM·Csus·F2·D2, 베이스만 적은 코드(/A, /Eb, /F, /F#, /C).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
import scorexml  # noqa: E402
from scorexml import build  # noqa: E402

_harmony = scorexml.harmony


def _local_harmony(sym, offset=0):
    """베이스만 적은 코드("/A")와 괄호 묶음 "( Gm C7 )"을 조옮김 가능한 코드 기호로 만든다."""
    if sym == "(Gm":  # 여는 괄호는 글자, Gm은 코드 기호
        return ('<direction placement="above"><direction-type><words relative-y="12">(</words></direction-type>'
                f"<offset>{offset - 2 * scorexml.U}</offset></direction>") + _harmony("Gm", offset)
    if sym == "C7)":  # 닫는 괄호는 코드 품질 표시 글자에 붙임
        return _harmony("C7", offset).replace("<kind>dominant</kind>", '<kind text="7)">dominant</kind>')
    if not sym.startswith("/"):
        return _harmony(sym, offset)
    step, acc = sym[1], sym[2:]
    alter = {"": "", "#": "1", "b": "-1"}[acc]
    bass = f"<bass-step>{step}</bass-step>" + (f"<bass-alter>{alter}</bass-alter>" if alter else "")
    off = f"<offset>{offset}</offset>" if offset else ""
    return (f'<harmony><root><root-step text="">{step}</root-step></root><kind text="">none</kind>'
            f"<bass>{bass}</bass>{off}</harmony>")


scorexml.harmony = _local_harmony

VERSE_A = "A3 4 크리 | C4 4 마스 | F4 6 에 | A3 2 는"
MEET = "r 4 | F4 2 주 | F4 2 님 | A4 2 과 | A4 2 만 | C5 2 나 | C5 2 는"

M = [
    # 1
    (VERSE_A, [(0, "FM")]),
    ("Bb3 6 축 | G4 2 복 | G4 8 을", [(0, "Bb/F")]),
    ("G3 4 크리스 | Bb3 4 마스 | E4 6 에 | G4 2 는", [(0, "C/F")]),
    ("G4 6 사 | F4 2 랑 | F4 8 을", [(0, "F2"), (12, "C/E")]),
    # 5
    (MEET, [(0, "Dm7"), (12, "D(b9)")]),
    ("C5 6 그 | Bb4 2 날 | D4 8 을", [(0, "Gm7"), (8, "G(b9)")]),
    ("C5 6 기 | Bb4 2 억 | D4 4 할 | E4 4 께", [(0, "CM"), (8, "Gm"), (12, "Gb(#11)")]),
    ("F4 8 요 | r 2 | F4 2 힘 | A4 2 들 | G4 2 어", [(0, "FM"), (12, "/A")]),
    # 9
    ("D4 2 지 | D4 2 칠 | A4 2 때 | G4 2 나 | r 4 | G4 2 가 | E4 2 슴", [(0, "Bb"), (8, "C/Bb")]),
    ("C4 2 아 | C4 2 플 | G4 2 때 | F4 2 도 | r 4 | F4 1 나 | G4 1 에 | A4 2 겐", [(0, "Am7"), (8, "Dm7")]),
    ("A4 2 주 | F4 2 님 | F4 2 밖 | D4 2 에 | C4 4 없 | Bb3 2 어 | C4 2", [(0, "Gm7"), (8, "C/E")]),
    ("C4 8 요 | r 2 | F4 2 언 | A4 2 제 | G4 2 나", [(0, "FM"), (10, "/Eb")]),
    # 13
    ("D4 4 내 | A4 2 맘 | G4 2 은 ~ | G4 4 | G4 2 항 | E4 2 상", [(0, "Bdim"), (8, "C/Bb"), (12, "E(#11)")]),
    ("C4 2 주 | D4 2 님 | D4 2 곁 | F4 2 에 ~ | F4 2 | G4 2 언 | A4 2 제 | Bb4 2 까 ~", [(0, "Am7"), (8, "Dm7")]),
    ("Bb4 2 | C5 2 지 | D5 2 라 | F4 2 도 ~ | F4 2 | Bb4 2 영 | D5 2 원 | C5 2 히 ~", [(0, "Gm7"), (8, "Gm7/F")]),
    ("C5 8 | r 8", [(0, "Csus"), (8, "Gm"), (12, "Gb(#11)")]),
    # 17
    ("A3 4 우 | C4 4 리 | F4 6 함 | A3 2 께", [(0, "FM"), (8, "Am6"), (12, "D7")]),
    ("Bb3 6 모 | G4 2 여 | G4 8 서", [(0, "Gm7"), (8, "/F")]),
    ("G3 4 주 | Bb3 4 님 | E4 6 노 | G4 2 래", [(0, "C/E"), (8, "C7")]),
    ("G4 6 불 | F4 2 러 | F4 8 요", [(0, "F"), (12, "A(b9)")]),
    # 21
    ("r 4 | F4 2 온 | F4 2 세 | A4 2 상 | A4 2 이 | C5 2 주 | C5 2 님", [(0, "Dm7"), (8, "Cm6"), (12, "Eb/F")]),
    ("C5 6 향 | Bb4 2 기 | D4 8 로", [(0, "Bb"), (8, "D2")]),
    ("C5 6 가 | Bb4 2 득 | D4 4 하 | E4 4 게", [(0, "Gm7"), (8, "Bb/C"), (12, "C7")]),
    ("F4 8 요 | r 8", [(0, "F"), (8, "(Gm"), (12, "C7)")], {"dc": "D.C.", "dc_at": 8}),
    # 25
    (VERSE_A.replace("크리 ", "크리스 "), [(0, "FM"), (8, "A/F")]),
    ("Bb3 6 축 | G4 2 복 | G4 8 을", [(0, "Gm7"), (8, "/F")]),
    ("G3 4 크리스 | Bb3 4 마스 | E4 6 에 | G4 2 는", [(0, "C"), (8, "C/E")]),
    ("G4 6 사 | F4 2 랑 | F4 8 을", [(0, "F"), (12, "C/E")]),
    # 29
    (MEET, [(0, "Dm7"), (12, "/F#")]),
    ("C5 6 그 | Bb4 2 날 | D4 8 을", [(0, "Gm7")]),
    ("C5 6 기 | Bb4 2 억 | D4 4 할 | E4 4 께", [(0, "Em6"), (8, "C7")]),
    ("F4 8 요 | r 8", [(0, "Dm"), (8, "/C")]),
]

if __name__ == "__main__":
    out = Path(__file__).with_name("크리스마스에는축복을.musicxml")
    xml = build("크리스마스에는 축복을", "", -1, M)
    dc = '<direction placement="above"><direction-type><words font-style="italic">D.C.</words>'
    assert dc in xml
    out.write_text(xml.replace(dc, dc.replace("above", "below")), encoding="utf-8")  # 원본처럼 오선 아래
    print(out)
