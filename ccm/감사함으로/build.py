"""감사함으로 (심종호) — 원본 이미지 직접 전사 → MusicXML.

음표 표기: "피치 길이(8분음표 단위) [가사] [플래그]"
  피치: G#4, Gn4(제자리표), B3, r(쉼표)
  플래그: ~ 붙임줄 시작, ( 이음줄 시작, ) 이음줄 끝
"""
from xml.sax.saxutils import escape
from pathlib import Path

A1 = "r 1 | G#4 1 여 ~ | G#4 1 | F#4 1 호 | F#4 1 와 | E4 2 를 | B3 1 즐"
A2 = "C#4 1 거 | E4 1 이 | C#4 1 불 | F#4 1 러 ~ | F#4 2 | r 2"
A3 = "r 1 | G#4 1 기 | G#4 1 쁨 | F#4 1 으 | F#4 1 로 | E4 2 주 | B3 1 께"
A4 = "A4 1 나 | G#4 1 아 | E4 1 가 | G#4 1 리 ~ ( | G#4 1 | F#4 1 ~ | F#4 2 )"
A5 = "r 1 | G#4 1 여 | G#4 1 호 | F#4 1 와 | F#4 1 하 | E4 1 나 | E4 1 님 | B3 1 난"
A6 = "C#4 1 주 | E4 1 의 | C#4 1 백 | F#4 1 성 ~ | F#4 2 | F#4 1 기 | G#4 1 르"
A7 = "A4 2 시 | G#4 2 는 | F#4 1 양 | E4 2 이 | E4 1 라 ~"
A8 = "E4 2 | r 2 | r 4"
A16 = "E4 2 | r 2 | r 1 | G#4 1 감 | A4 1 사 | B4 1 함 ~"
C1 = "B4 1 | E4 1 으 | E4 2 로 | r 1 | C#4 1 주 | E4 1 를 | B4 1 높 ~"
C2 = "B4 1 | E4 1 이 | E4 2 며 | r 2 | E4 1 그 | A4 1 문 ~"
C3 = "A4 2 | Gn4 1 에 ( | F#4 1 ) | E4 1 들 | F#4 1 어 | E4 1 가 | G#4 1 서 ~"
C4 = "G#4 2 | r 2 | r 1 | G#4 1 찬 | A4 1 송 | B4 1 함 ~"
C5 = "B4 1 | E4 1 으 | E4 2 로 | r 2 | C#5 1 그 | B4 1 이 ~"
C6 = "B4 1 | G#4 1 름 ( | F#4 1 ) | E4 1 을 ~ | E4 2 | r 1 | C#4 1 송"
C7 = "A4 2 축 | B4 2 할 | Gn4 1 지 ( | F#4 1 ) | E4 1 어 | E4 1 다 ~"

MEASURES = [
    (A1, [(0, "E"), (4, "E/G#")]), (A2, [(0, "A"), (4, "A/B")]),
    (A3, [(0, "E"), (4, "E/G#")]), (A4, [(0, "A"), (4, "A/B")]),
    (A5, [(0, "E"), (4, "E/G#")]), (A6, [(0, "A"), (4, "A/B")]),
    (A7, [(0, "D"), (4, "A"), (7, "E")]), (A8, []),
    (A1, [(0, "E"), (4, "E/G#")]), (A2, [(0, "A"), (4, "A/B")]),
    (A3, [(0, "E"), (4, "E/G#")]), (A4, [(0, "A"), (4, "A/B")]),
    (A5, [(0, "C#m"), (4, "Bm7")]), (A6, [(0, "A"), (4, "F#/A#")]),
    (A7, [(0, "F#m"), (4, "A/B"), (7, "E")]), (A16, []),
    (C1, [(0, "A")]), (C2, [(0, "E/G#")]),
    (C3, [(0, "F#m7"), (4, "A/B")]), (C4, [(0, "Emaj7"), (2, "Bm7"), (5, "E7")]),
    (C5, [(0, "A")]), (C6, [(0, "G#m7"), (4, "C#7b9")]),
    (C7, [(0, "F#m"), (4, "A/B"), (7, "E")]), (A16, []),
    (C1, [(0, "A")]), (C2, [(0, "E/G#")]),
    (C3, [(0, "F#m7"), (4, "A/B")]), (C4, [(0, "Emaj7"), (2, "Bm7"), (5, "E7")]),
    (C5, [(0, "A")]), (C6, [(0, "G#m7"), (4, "C#7b9")]),
    (C7, [(0, "F#m"), (4, "B"), (7, "E")]), (A8, []),
]

TYPES = {1: ("eighth", 0), 2: ("quarter", 0), 3: ("quarter", 1), 4: ("half", 0)}
ALTER = {"#": 1, "b": -1, "n": 0}
KEY_SHARPS = {"F", "C", "G", "D"}  # E장조


def step_alter(s):
    alter = ALTER.get(s[1:2], 1 if s[0] in KEY_SHARPS else 0) if len(s) > 1 else (1 if s[0] in KEY_SHARPS else 0)
    return s[0], alter


def root_xml(tag, name):
    step, rest = name[0], name[1:]
    alter = 1 if rest.startswith("#") else -1 if rest.startswith("b") else 0
    x = f"<{tag}-step>{step}</{tag}-step>"
    if alter:
        x += f"<{tag}-alter>{alter}</{tag}-alter>"
    return x, rest[1:] if alter else rest


def harmony(sym):
    main, _, bass = sym.partition("/")
    root, quality = root_xml("root", main)
    degree = ""
    if quality.endswith("b9"):
        quality, degree = quality[:-2], "<degree><degree-value>9</degree-value><degree-alter>-1</degree-alter><degree-type>add</degree-type></degree>"
    kind = {"": "major", "m": "minor", "m7": "minor-seventh", "7": "dominant", "maj7": "major-seventh"}[quality]
    x = f"<harmony><root>{root}</root><kind>{kind}</kind>"
    if bass:
        b, _ = root_xml("bass", bass)
        x += f"<bass>{b}</bass>"
    return x + degree + "</harmony>"


def note_xml(tok, tie_stop):
    parts = tok.split()
    pitch, dur, rest = parts[0], int(parts[1]), parts[2:]
    flags = {p for p in rest if p in "~()"}
    lyric = next((p for p in rest if p not in "~()"), None)
    if lyric is None and pitch != "r" and not tie_stop:  # 가사 없는 음표엔 "-", 붙임줄 뒷음 제외 (스킬 표기 규칙)
        lyric = "-"
    typ, dots = TYPES[dur]
    x = "<note>"
    if pitch == "r":
        x += "<rest/>"
    else:
        step, alter = step_alter(pitch[:-1])
        x += f"<pitch><step>{step}</step>" + (f"<alter>{alter}</alter>" if alter else "") + f"<octave>{pitch[-1]}</octave></pitch>"
    x += f"<duration>{dur}</duration>"
    if tie_stop:
        x += '<tie type="stop"/>'
    if "~" in flags:
        x += '<tie type="start"/>'
    x += f"<type>{typ}</type>" + "<dot/>" * dots
    if pitch != "r" and pitch[1:2] == "n":
        x += "<accidental>natural</accidental>"
    nots = ""
    if tie_stop:
        nots += '<tied type="stop"/>'
    if "~" in flags:
        nots += '<tied type="start"/>'
    if "(" in flags:
        nots += '<slur type="start" number="1"/>'
    if ")" in flags:
        nots += '<slur type="stop" number="1"/>'
    if nots:
        x += f"<notations>{nots}</notations>"
    if lyric:
        x += f'<lyric number="1"><syllabic>single</syllabic><text>{escape(lyric)}</text></lyric>'
    return x + "</note>", "~" in flags


def build():
    out, tie = [], False
    for i, (line, chords) in enumerate(MEASURES, 1):
        chord_at = dict(chords)
        m = f'<measure number="{i}">'
        if i > 1 and i % 4 == 1:  # 원본처럼 한 줄 4마디
            m += '<print new-system="yes"/>'
        if i == 1:
            m += ("<attributes><divisions>2</divisions><key><fifths>4</fifths></key>"
                  "<time><beats>4</beats><beat-type>4</beat-type></time>"
                  "<clef><sign>G</sign><line>2</line></clef></attributes>")
        pos = 0
        for tok in line.split(" | "):
            if pos in chord_at:
                m += harmony(chord_at[pos])
            nx, tie = note_xml(tok, tie)
            m += nx
            pos += int(tok.split()[1])
        assert pos == 8, f"measure {i}: {pos} eighths"
        if i == len(MEASURES):
            m += '<barline location="right"><bar-style>light-heavy</bar-style></barline>'
        out.append(m + "</measure>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">\n'
            '<score-partwise version="3.1">'
            "<work><work-title>감사함으로</work-title></work>"
            '<identification><creator type="composer">Words &amp; Music by 심종호</creator></identification>'
            # A4, 좌우 여백 10mm(57 tenths)·상하 15mm
            "<defaults><scaling><millimeters>7</millimeters><tenths>40</tenths></scaling>"
            "<page-layout><page-height>1697</page-height><page-width>1200</page-width>"
            '<page-margins type="both"><left-margin>57</left-margin><right-margin>57</right-margin>'
            "<top-margin>85</top-margin><bottom-margin>85</bottom-margin></page-margins>"
            "</page-layout></defaults>"
            '<part-list><score-part id="P1"><part-name print-object="no">Voice</part-name></score-part></part-list>'
            '<part id="P1">' + "".join(out) + "</part></score-partwise>\n")


if __name__ == "__main__":
    Path(__file__).with_name("감사함으로.musicxml").write_text(build(), encoding="utf-8")
