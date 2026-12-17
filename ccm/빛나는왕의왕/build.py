"""빛나는 왕의 왕 (원제: 위대하신 주 / How great is our God, Chris Tomlin, 제이어스 J-US) — 원본 이미지 직접 전사.

원본: originals/위대하신주.png (사용자 제공, Scored by J. SKY, blog.naver.com/jskyscore)
원본 F장조 → 악보는 A장조로 옮겨 만듦(transpose). 4/4, ♩=79, 42마디: Intro(1~9, 1·2번 괄호 도돌이) · Verse(10~23, 1~2절) · Chorus(24~33, 𝄋, Fine) · Bridge(34~42, D.S. al Fine).
원본처럼 줄 끝에서 나뉜 마디(9|10, 16|17, 23|24, 28|29, 37|38)는 따로 번호를 매긴 짧은 마디로 둠.
괄호 음표(@): 3·5마디 끝 (C4), 12마디 끝 (C4)는 2절만 부름("시").
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

I2 = "G4 2 | A4 2 | C4 4 | G4 2 | A4 2 | C4 4"
I3 = "G4 2 | A4 2 | C5 4 | G4 2 | A4 2 | C5 2 | C4 2 @"
SH = {"short": True}

# 원본은 F장조. 기본 조를 A장조로 두려고 빌드할 때 장3도 위로 옮긴다 (음 이름 2칸·반음 4개).
LETTERS = "CDEFGAB"
SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def _up(name, octave=None):
    """음 이름(+옥타브)을 장3도 위로: Bb3 → D4, F → A, C# → E#"""
    step, acc = name[0], name[1:]
    alter = {"": 0, "b": -1, "#": 1, "n": 0}[acc]
    i = LETTERS.index(step) + 2
    new = LETTERS[i % 7]
    target = SEMI[step] + alter + 4
    diff = target - SEMI[new] - (12 if i >= 7 else 0)
    new_acc = {-1: "b", 0: "", 1: "#"}[diff]
    if octave is None:
        return new + new_acc
    return new + new_acc + str(octave + (1 if i >= 7 else 0))


def up_pitch(p):
    if p == "r":
        return p
    return "+".join(_up(q[:-1], int(q[-1])) for q in p.split("+"))


def up_chord(c):
    if c.startswith("(") and c.endswith(")"):
        return "(" + up_chord(c[1:-1]) + ")"
    main, _, bass = c.partition("/")
    n = 2 if main[1:2] in ("b", "#") else 1
    out = _up(main[:n]) + main[n:]
    return out + ("/" + _up(bass) if bass else "")


def transpose(measures):
    out = []
    for line, chords, *opt in measures:
        toks = [" ".join([up_pitch(t.split()[0])] + t.split()[1:]) for t in line.split(" | ")]
        out.append((" | ".join(toks), [(p, up_chord(c)) for p, c in chords], *opt))
    return out

M = [
    # Intro
    ("G4 2 | A4 2 | C5 4 | G4 2 | A4 2 | C5 4", [(0, "F2")], {"rehearsal": "Intro", "tempo": 79}),
    (I2, []),
    (I3, [(0, "Dm11")]),
    (I2, []),
    (I3, [(0, "Bb2")]),
    (I2, []),
    (I2, [(0, "F")]),
    ("C4+E4+G4 6 | Bb3+D4+F4 8 ~ | Bb3+D4+F4 2", [(0, "C/Bb"), (6, "Bb")],
     {"ending": (1, "start"), "ending_end": (1, "stop"), "repeat_end": True}),
    ("E3+G3+C4 6 | D3+F3+Bb3 8", [(0, "C/Bb"), (6, "Bb")],
     {"ending": (2, "start"), "ending_end": (2, "discontinue"), "short": True, "double": True}),
    # Verse
    ("C4 2 빛/영", [], {"short": True, "rehearsal": "Verse"}),
    ("F4 4 나/원 | C4 2 는/한 | C4 2 왕/주 ~ | C4 4 | A3 2 의/의 | C4 2 왕/주 ~", [(0, "F2")]),
    ("C4 6 | r 2 | r 6 | C4 2 /시 @", [(0, "C/F"), (6, "F")]),
    ("F4 4 영/간 | C4 2 광/의 | C4 2 의/주 ~ | C4 4 | A3 2 주/관 | C4 2 님/자 ~", [(0, "Dm7")]),
    ("C4 4 | r 2 | A3 2 온/알 | Bb3 2 땅/파 | A3 1 기/와 | Bb3 1 뻐/오 ~ | Bb3 2 | A3 2 하/메", [(0, "C/D"), (6, "Dm7")]),
    ("C4 4 라/가 | r 2 | A3 2 온/알 | Bb3 2 땅/파 | A3 1 기/와 | Bb3 1 뻐/오 ~ | Bb3 2 | A3 2 하/메", [(0, "Bb2")]),
    ("C4 6 라/가 | r 2 | r 4", [(0, "C/Bb"), (6, "Bb2")], SH),
    ("C4 2 광/삼 | F4 2 채/위 ~", [], SH),
    ("F4 4 | C4 2 의/의 | C4 2 옷/하 ~ | C4 4 | A3 2 입/나 | C4 2 고/님 ~", [(0, "F2")]),
    ("C4 6 | r 2 | r 6 | C4 2 어/아", [(0, "C/F"), (6, "F")]),
    ("F4 4 두/바 | C4 2 움/성 | C4 2 물/령 ~ | C4 4 | A3 2 리/예 | C4 2 쳐/수 ~", [(0, "Dm7")]),
    ("C4 4 | r 2 | A3 2 저/사 | Bb3 2 원/자 | A3 1 수/와 | Bb3 1 는/어 ~ | Bb3 1 | A3 1 떠/린 | C4 2 네/양 ~",
     [(0, "C/D"), (6, "Dm7")]),
    ("C4 6 | A3 2 저/사 | Bb3 2 원/자 | A3 1 수/와 | Bb3 1 는/어 ~ | Bb3 1 | A3 1 떠/린 | C4 2 네/양 ~", [(0, "Bb2")]),
    ("C4 6 | r 2 | r 4", [(0, "C/Bb"), (6, "Bb")], {"short": True, "double": True}),
    # Chorus
    ("C4 2 위 | F4 2 대 ~", [], {"short": True, "double": True, "rehearsal": "Chorus"}),
    ("F4 8 | r 2 | C4 2 하 | G4 3 신 | F4 1 주 ~", [(0, "F2")], {"segno": True}),
    ("F4 8 | A4 2 찬 | G4 1 양 | G4 1 해 ~ | G4 2 | F4 2 위 ~", []),
    ("F4 2 | F4 6 대 | r 2 | C4 2 하 | G4 3 신 | F4 1 주 ~", [(0, "Dm7")]),
    ("F4 4 | r 2", [], SH),
    ("C4 1 모 | C4 1 두 | A4 2 알 | G4 1 게 | G4 1 되 ~ | G4 2 | F4 2 리 ~", [], SH),
    ("F4 2 | F4 6 라 | r 4 | C4 2 위 | G4 2 대 ~", [(0, "Bb2")]),
    ("G4 8 | r 2 | C4 2 하 | C4 2 신 | F4 2 주 ~", [(0, "Csus4"), (10, "C7sus4")]),
    ("F4 16", [(0, "F2")]),
    ("r 6 | r 2 | r 8", [(0, "F2"), (6, "(Fsus4)")], {"fine": 8, "final": True}),
    # Bridge
    ("A4 4 모 | Bb4 2 든 | A4 2 이 ~ | A4 2 | G4 2 름 | G4 3 위 | F4 1 에 ~", [(0, "F2")], {"rehearsal": "Bridge"}),
    ("F4 12 | r 4", []),
    ("A4 4 뛰 | Bb4 2 어 | A4 2 나 ~ | A4 2 | G4 2 신 | G4 3 이 | F4 1 름 ~", [(0, "Dm7")]),
    ("F4 12 | r 2", [], SH),
    ("G4 2 다", [], SH),
    ("A4 4 찬 | Bb4 2 양 | A4 2 해 ~ | A4 4 | F4 2 위 | G4 2 대 ~", [(0, "Bb2")]),
    ("G4 8 | r 2 | C4 2 하 | C4 2 신 | F4 2 주 ~", [(0, "C")]),
    ("F4 16 ~", [(0, "Fadd2")]),
    ("F4 6 | r 2 | r 4 | C4 2 위 | F4 2 대", [(0, "Bb/C"), (6, "C7")], {"ds": "D.S. al Fine", "ds_at": 12, "double": True}),
]

if __name__ == "__main__":
    out = Path(__file__).with_name("빛나는왕의왕.musicxml")
    out.write_text(build("빛나는 왕의 왕", "", 3, transpose(M), breaks=[5, 10, 17, 24, 29, 34, 38], spatium=1.35), encoding="utf-8")
    print(out)
