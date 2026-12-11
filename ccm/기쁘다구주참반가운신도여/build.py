"""기쁘다 구주 + 참 반가운 신도여 (메들리) — 원본 이미지(PDF 2쪽) 직접 전사.

출처: ISAIAH 6tyone 콘티 악보 (originals/20261213_주일오후.pdf 2~3쪽)
작사: I. Watts
작곡: G.F. Handel, J.F. Wade's Cantus Diversi
편곡: Arr. by L. Mason / Re-ARRANGED BY 아이자야씩스티원
구성: 1부 D장조 4/4 q=100 (Intro, verse 4절, Interlude, 6/4·2/4 마디) → 2부 A장조 q=108
      (Intro & Outro, verse 3절, pre chorus 3절, chorus). 악보 상단에는 제목만 표기.
Intro/Interlude 화음: Gmaj7 마디 = B4·D5·F#5 / B4·D5·E5, D/F# 마디 = A4·D5·E5 / A4·D5 번갈아 (원본 450dpi 확대 판독).
전사 단순화: Interlude 첫 박의 괄호 친 D4(앞 절 끝음 "라")는 첫 화음에 함께 넣음.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build, fill_dash  # noqa: E402


def comp(chords, first=None):
    """Intro/Interlude 화음 리듬 패턴 (16분음표 16개): X X Y r X r X r Y Y
    X = 박 머리 화음, Y = 두 번째 화음 (원본에서 두 화음이 번갈아 나옴)"""
    x, y = chords
    f = first or x
    return f"{f} 2 | {x} 2 | {y} 2 | r 1 | {x} 1 | r 1 | {x} 1 | r 2 | {y} 2 | {y} 2"


GM = ("B4+D5+F#5", "B4+D5+E5")  # Gmaj7
DF = ("A4+D5+E5", "A4+D5")  # D/F#
I = {"instr": True}


def mk(line, chords=(), **opt):
    return (line, list(chords), opt)


# ---- 1부 (D장조) ----
M = []
M += [mk(comp(GM), [(0, "Gmaj7")], repeat_start=True, rehearsal="Intro", tempo=100, instr=True),
      mk(comp(GM), [], instr=True),
      mk(comp(DF), [(0, "D/F#")], instr=True),
      mk(comp(DF), [], repeat_end=True, instr=True)]
# verse 1~4절 (가사 "1절/2절/3절/4절")
M += [
    mk("D5 4 기/구/온/은 | C#5 3 쁘/세/세/혜 | B4 1 다/주/상/와 | A4 6 구/탄/죄/진 | G4 2 주/생/를/리",
       [(0, "Gmaj7")], repeat_start=True, rehearsal="verse"),
    mk("F#4 4 오/했/사/되 | E4 4 셨/으/하/신 | D4 4 네/니/러/주 | r 2 | A4 2 만/다/주/다", [(0, "D/F#")]),
    mk("B4 6 백/찬/예/주 | B4 2 성/양/수/관 | C#5 6 맞/하/오/하 | C#5 2 으/여/셨/시", [(0, "G"), (8, "A")]),
    mk("D5 12 라/라/네/니 | r 2 | D5 2 온/이/죄/만", [(0, "Bm7"), (8, "D/F#")]),
    mk("D5 2 교/세/와/국 ( | C#5 2 ) | B4 2 회/상/슬/백 ( | A4 2 ) | A4 3 여/의/픔/성 ( | G4 1 | F#4 2 ) | D5 2 다/만/몰/구",
       [(0, "G"), (8, "D/F#")]),
    mk("D5 2 일/물/아/주 ( | C#5 2 ) | B4 2 어/들/내/앞 ( | A4 2 ) | A4 3 나/아/고/에 ( | G4 1 | F#4 2 ) | F#4 2 다/다/다/다",
       [(0, "Em7"), (8, "D/F#"), (11, "A/C#")]),
    mk("F#4 2 찬/화/구/경 | F#4 2 양/답/원/배 | F#4 2 하/하/하/하 | F#4 1 여/여/시/여 ( | G4 1 ) | A4 2 라/라/네/라 | r 4 | G4 1 다/다/다/다 ( | F#4 1 )",
       [(0, "Bm")]),
    mk("E4 2 찬/화/구/경 | E4 2 양/답/원/배 | E4 2 하/하/하/하 | E4 1 여/여/시/여 ( | F#4 1 ) | G4 4 라/라/네/라 | r 2 | F#4 1 다/다/다/다 ( | E4 1 )",
       [(0, "A/C#")]),
    mk("D4 2 찬/화/구/경 ( | D5 4 ) | B4 2 양/답/원/배 | A4 3 찬/화/구/경 ( | G4 1 | F#4 2 ) | G4 2 양/답/원/배 | F#4 4 하/하/하/하 | E4 4 여/여/시/여",
       [(0, "D/F#"), (8, "G"), (16, "A")], time=(6, 4)),
]
# Interlude (1·2번 괄호), 3번, 4번 괄호
M += [
    mk(comp(GM, "D4+B4+D5+F#5").replace("D4+B4+D5+F#5 2", "D4+B4+D5+F#5 2 라", 1), [(0, "Gmaj7")],
       rehearsal="Interlude", time=(4, 4), ending=("1, 2", "start"), instr=True),
    mk(comp(GM), [], instr=True),
    mk(comp(DF), [(0, "D/F#")], instr=True),
    mk(comp(DF), [], repeat_end=True, ending_end=("1, 2", "stop"), instr=True),
    mk("D4 16 네", [(0, "D")], ending=(3, "start"), ending_end=(3, "stop"), repeat_end=True),
    mk("D4 4 라 | r 2 | F#4 1 다 ( | E4 1 )", [], ending=(4, "start"), time=(2, 4)),
    mk("D4 2 경 ( | D5 4 ) | B4 2 배 | A4 3 경 ( | G4 1 | F#4 2 ) | G4 2 배",
       [(0, "D/F#"), (8, "G")], time=(4, 4), ending_end=(4, "discontinue")),
    mk("F#4 16 하", [(0, "A")]),
    mk("A4 16 여", []),
    mk("D5 16 라 ~", [(0, "D")]),
    mk("D5 16", []),
]

# ---- 2부 (A장조, q=108) ---- 조표 #3: F·C·G는 자동으로 #
OUT_A = "r 4 | F5 4 | E5 2 | r 2 | C5 4"
OUT_B = "B4 2 | r 2 | F4 4 | E4 2 | r 2 | E4 1 | F4 1 | A4 2"
CH_A = [(0, "Dmaj7"), (12, "F#m7")]
CH_B = [(0, "E"), (12, "A/C#")]
# Intro & Outro (4마디) + 한 번 더 (마지막에 "참/저/여" 가사)
M += [mk(OUT_A, CH_A, key=3, tempo=108, rehearsal="Intro & Outro", instr=True),
      mk(OUT_B, CH_B, instr=True), mk(OUT_A, CH_A, instr=True),
      mk("B4 8 | r 8", [(0, "E"), (8, "A")], instr=True),
      mk(OUT_A, CH_A, instr=True), mk(OUT_B, CH_B, instr=True), mk(OUT_A, CH_A, instr=True),
      mk("B4 8 | r 4 | A4 4 참/저/여", [(0, "E"), (12, "A")], nodash=2)]

# verse (3절)
M += [
    mk("A4 8 반/천/호 | E4 4 가/사/와 | A4 4 운/여/의", [(0, "D")], rehearsal="verse"),
    mk("B4 8 신/찬/말 | E4 4 도/송/씀 | E4 4 여/을/이", [(0, "E")]),
    mk("C5 4 다/높/육 ( | B4 4 ) | C5 4 이/이/신 | D5 4 리/불/을", [(0, "F#m")]),
    mk("C5 6 와/러/입 | B4 2 서/서/어 ~ | B4 4 | A4 4 베/온/날", [(0, "A/C#")]),
    mk("A4 8 들/광/구 | G4 4 레/활/원 | F4 4 헴/한/할", [(0, "D")]),
    mk("G4 4 성/천/구 ( | A4 4 ) | B4 4 내/지/주 | C5 4 에/를/가", [(0, "E")]),
    mk("G4 8 가/올/되 | F4 6 봅/리/셨 | E4 2 시/게/도", [(0, "F#m")]),
    mk("E4 12 다/해/다 | E4 4 저/주/늘", [(0, "A/C#")]),
]
# pre chorus (3절)
M += [
    mk("E5 8 구/하/감 | D5 4 유/나/사 | C5 4 에/님/한", [(0, "D")], rehearsal="pre chorus"),
    mk("D5 8 누/에/찬 | C5 4 이/게/송 | C5 4 신/늘/을", [(0, "E")]),
    mk("B4 4 아/영/돌 ( | C5 4 ) | A4 4 기/광/려 | B4 4 를/돌/보", [(0, "F#m")]),
    mk("G4 6 보/리/내 ( | F4 2 | E4 2 고/고/고 ) | r 2 | A4 4 엎//", [(0, "E/G#"), (8, "A"), (12, "A/C#")]),
]
# chorus
M += [
    mk("A4 4 드 ( | G4 4 ) | A4 4 려 | B4 4 절", [(0, "D")], rehearsal="chorus"),
    mk("A4 8 하 | E4 4 세 | C5 4 엎", [(0, "E")]),
    mk("C5 4 드 ( | B4 4 ) | C5 4 려 | D5 4 절", [(0, "F#m")]),
    mk("C5 6 하 | B4 2 세 | r 4 | C5 4 엎", [(0, "E/G#"), (8, "A"), (12, "A/C#")]),
    mk("D5 4 드 ( | C5 4 ) | B4 4 려 | A4 4 절", [(0, "D"), (8, "A/C#")]),
    mk("G4 8 하 | A4 4 세 | D5 4 구", [(0, "Bm")]),
    mk("C5 8 세 | B4 6 주 | A4 2 났", [(0, "E")]),
    mk("A4 16 네", [(0, "A")], final=True),
]


def dashify(measures):
    """가사 있는 구간만 멜리스마 음에 "-" 자동 기입 (악기 구간은 건너뜀)"""
    out, verses, tie = [], set(), False
    for line, chords, opt in measures:
        if opt.get("instr"):
            verses.clear()
            tie = False
            out.append((line, chords, opt))
            continue
        toks = []
        for n, tok in enumerate(line.split(" | ")):
            if not tie and n >= opt.get("nodash", 0):
                tok = fill_dash(tok, verses)
            tie = "~" in tok.split()
            toks.append(tok)
        out.append((" | ".join(toks), chords, opt))
    return out


MEASURES = dashify(M)

if __name__ == "__main__":
    xml = build("기쁘다 구주 + 참 반가운 신도여", "", 2, MEASURES, dash=False, spatium=1.6, vmargin=12,
                breaks=[5, 9, 12, 14, 18, 21, 25, 29, 33, 37, 41, 45, 49])
    Path(__file__).with_name("기쁘다구주참반가운신도여.musicxml").write_text(xml, encoding="utf-8")
