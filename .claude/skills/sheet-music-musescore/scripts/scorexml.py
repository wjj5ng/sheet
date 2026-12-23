"""단선율 + 코드 + 가사(여러 절) 악보를 MusicXML로 만드는 범용 빌더.

음표 토큰: "피치 길이 [가사] [플래그]"  (토큰 사이 구분은 " | ")
  피치: G#4, Gn4(제자리표), Bb3, r(쉼표)
  길이: 16분음표 단위 (1=16분, 2=8분, 3=점8분, 4=4분, 6=점4분, 8=2분, 12=점2분, 16=온)
        셋잇단: 뒤에 t (2t=셋잇단 8분, 4t=셋잇단 4분). 연속 3개가 한 묶음
  가사: "1절/2절" — 한쪽만 있으면 "감/" 또는 "/예". 음절 나눔(영어)은 끝에 "-": "Je-" | "sus" → Je - sus
  플래그: ~ 붙임줄 시작, ( 이음줄 시작, ) 이음줄 끝, ^ 늘임표(fermata), @ 괄호 음표 (C4) — 선택음
  코드 이름 전체 괄호: "(Fsus4)" → 괄호 포함 표기
마디: (토큰 문자열, [(16분 위치, 코드명), ...], {옵션})
  옵션: repeat_start, repeat_end, ending=(번호, "start"|"stop"|"discontinue"),
        ending_end=(번호, "stop"|"discontinue"), final,
        segno (마디 앞 𝄋), ds="D.S." (마디 끝 달세뇨 문구, ds_at=16분 위치로 붙일 음표 지정), text="..." (마디 앞 위쪽 글씨),
        coda (마디 앞 𝄌), double (마디 끝 겹세로줄), fine=16분 위치 (그 음표 위 "Fine"), dc="D.C. al Fine" (다카포 문구, dc_at=16분 위치로 붙일 음표 지정),
        pickup (못갖춘마디 — 길이 검사 생략, 마디 번호 0),
        short (끝 마디가 못갖춘마디를 보충해 짧을 때 — 길이 검사만 생략, 번호 유지),
        time=(2, 4) (이 마디부터 박자 변경 — 되돌릴 때도 다음 마디에 time=(4, 4)),
        key=2 (이 마디부터 조 변경, 조표 #개수·♭은 음수),
        rehearsal="Intro" (구간 표시 상자), tempo=100 (빠르기 표시)
  화음(겹친 음): 피치를 "+"로 연결 — "B4+D5+G5 2" (가사·이음줄은 첫 음에만, 붙임줄 ~는 모든 음에)
  괄호 번호 여러 개: ending=("1, 2", "start") → "1.2."
코드 품질: KINDS 키 + TEXT_KINDS 키(원본 표기 그대로: D2, Esus)
코드 위치가 음표 시작점이 아니면(예: 온음표 위 2·3·4박 코드) 그 음표에 offset으로 붙임
"""
from xml.sax.saxutils import escape

U = 3  # 16분음표당 division (셋잇단 표현용)
DIV = 4 * U  # 4분음표당 division
TYPES = {1: ("16th", 0), 2: ("eighth", 0), 3: ("eighth", 1), 4: ("quarter", 0),
         6: ("quarter", 1), 8: ("half", 0), 12: ("half", 1), 16: ("whole", 0)}
FLAGS = {"~", "(", ")", "^", "@"}  # ^ = 늘임표(fermata), @ = 괄호 음표(선택음)
HYPHEN = set()  # 하이픈으로 다음 음절에 이어지는 중인 절 번호 (build마다 초기화)
KINDS = {"": "major", "m": "minor", "m7": "minor-seventh", "7": "dominant",
         "maj7": "major-seventh", "6": "major-sixth", "m6": "minor-sixth",
         "sus4": "suspended-fourth", "dim": "diminished", "aug": "augmented", "9": "dominant-ninth",
         "m9": "minor-ninth", "maj9": "major-ninth", "11": "dominant-11th", "m11": "minor-11th",
         "dim7": "diminished-seventh", "m7b5": "half-diminished"}
TEXT_KINDS = {"add9": "other", "2": "other", "add2": "other", "(add2)": "other", "sus": "suspended-fourth", "M7": "major-seventh",
              "(sus4)": "suspended-fourth", "7sus4": "other", "7(sus4)": "other", "7(#11)": "other",
              "o7": "diminished-seventh", "m7(b5)": "half-diminished", "7(b9)": "other",
              "(b9)": "other",
              "M": "major", "M9": "major-ninth", "(#11)": "other", "(add9)": "other", "ad2": "other",
              "(b5)": "other", "7(b5)": "other", "sus2": "other", "m(add2)": "other", "(9)": "other"}  # 표시 글자를 원본대로 강제


def key_alters(fifths):
    order = "FCGDAEB" if fifths >= 0 else "BEADGCF"
    return {s: (1 if fifths > 0 else -1) for s in order[:abs(fifths)]}


def _root(tag, name):
    step, rest = name[0], name[1:]
    n = 2 if rest[:2] == "##" else 1 if rest[:1] in "#b" and rest else 0  # ## = 겹올림(D#/F##)
    alter = n if rest[:1] == "#" else -1 if n else 0
    x = f"<{tag}-step>{step}</{tag}-step>" + (f"<{tag}-alter>{alter}</{tag}-alter>" if alter else "")
    return x, rest[n:]


def harmony(sym, offset=0):
    if sym.startswith("(") and sym.endswith(")"):  # 괄호 코드 "(Fsus4)": MuseScore가 코드 기호의 괄호를 버려 글자로 표시
        return (f'<direction placement="above"><direction-type><words font-weight="bold">{escape(sym.replace("b", "♭"))}'
                f'</words></direction-type>' + (f"<offset>{offset}</offset>" if offset else "") + "</direction>")
    main, _, bass = sym.partition("/")
    root, quality = _root("root", main)
    degree = ""
    if quality.endswith("b9"):
        quality = quality[:-2]
        degree = ("<degree><degree-value>9</degree-value><degree-alter>-1</degree-alter>"
                  "<degree-type>add</degree-type></degree>")
    kind = (f'<kind text="{quality}">{TEXT_KINDS[quality]}</kind>' if quality in TEXT_KINDS
            else f"<kind>{KINDS[quality]}</kind>")
    x = f"<harmony><root>{root}</root>{kind}"
    if bass:
        x += f"<bass>{_root('bass', bass)[0]}</bass>"
    return x + degree + (f"<offset>{offset}</offset>" if offset else "") + "</harmony>"


def parse_dur(token):
    """길이 토큰 → (division 수, 기본 길이(16분 단위), 셋잇단 여부)"""
    triplet = token.endswith("t")
    base = int(token.rstrip("t"))
    return (base * U * 2 // 3 if triplet else base * U), base, triplet


def note_xml(tok, tie_stop, alters, tup):
    """tup: [셋잇단 묶음 안에서의 순번] — 호출 간 상태 유지용"""
    parts = tok.split()
    pitch, rest = parts[0], parts[2:]
    dur, base, triplet = parse_dur(parts[1])
    flags = {p for p in rest if p in FLAGS}
    lyric = next((p for p in rest if p not in FLAGS), "")
    typ, dots = TYPES[base]
    x = "<note>"
    if pitch == "r":
        x += "<rest/>"
    else:
        first = pitch.split("+")[0]
        step, acc, octave = first[0], first[1:-1], first[-1]
        alter = {"#": 1, "b": -1, "n": 0}[acc] if acc else alters.get(step, 0)
        x += (f"<pitch><step>{step}</step>" + (f"<alter>{alter}</alter>" if alter else "")
              + f"<octave>{octave}</octave></pitch>")
    x += f"<duration>{dur}</duration>"
    if tie_stop:
        x += '<tie type="stop"/>'
    if "~" in flags:
        x += '<tie type="start"/>'
    x += f"<type>{typ}</type>" + "<dot/>" * dots
    if pitch[1:2] == "n":
        x += "<accidental>natural</accidental>"
    if triplet:
        x += "<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>"
    paren = '<notehead parentheses="yes">normal</notehead>' if "@" in flags else ""
    x += paren
    nots = ('<tied type="stop"/>' if tie_stop else "") + ('<tied type="start"/>' if "~" in flags else "")
    if triplet:
        tup[0] += 1
        nots += '<tuplet type="start" bracket="no"/>' if tup[0] == 1 else ""
        nots += '<tuplet type="stop"/>' if tup[0] == 3 else ""
        tup[0] %= 3
    nots += '<slur type="start" number="1"/>' if "(" in flags else ""
    nots += '<slur type="stop" number="1"/>' if ")" in flags else ""
    nots += '<fermata type="upright"/>' if "^" in flags else ""
    if nots:
        x += f"<notations>{nots}</notations>"
    for n, text in enumerate(lyric.split("/"), 1):
        if text:
            # 영어 등 음절을 나눈 가사: "Je-" | "sus" → 음절 사이 하이픈 (begin/middle/end)
            cont = len(text) > 1 and text.endswith("-")
            if cont:
                text = text[:-1]
            syl = "single" if text == "-" else (("middle" if n in HYPHEN else "begin") if cont
                                                 else ("end" if n in HYPHEN else "single"))
            if text != "-":
                (HYPHEN.add if cont else HYPHEN.discard)(n)
            x += f'<lyric number="{n}"><syllabic>{syl}</syllabic><text>{escape(text)}</text></lyric>'
    for extra in pitch.split("+")[1:]:  # 화음: "B4+D5+G5" — 첫 음 뒤에 <chord/> 음 추가 (가사·붙임줄은 첫 음만)
        step, acc, octave = extra[0], extra[1:-1], extra[-1]
        alter = {"#": 1, "b": -1, "n": 0}[acc] if acc else alters.get(step, 0)
        x += ("</note><note><chord/><pitch><step>" + step + "</step>" + (f"<alter>{alter}</alter>" if alter else "")
              + f"<octave>{octave}</octave></pitch><duration>{dur}</duration>"
              + ('<tie type="stop"/>' if tie_stop else "") + ('<tie type="start"/>' if "~" in flags else "")
              + f"<type>{typ}</type>" + "<dot/>" * dots)
        if acc == "n":
            x += "<accidental>natural</accidental>"
        if triplet:
            x += "<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>"
        x += paren
        cn = ('<tied type="stop"/>' if tie_stop else "") + ('<tied type="start"/>' if "~" in flags else "")
        if cn:
            x += f"<notations>{cn}</notations>"
    return x + "</note>", "~" in flags, dur


def fill_dash(tok, verses):
    """가사 없는 음표(쉼표 제외)에 "-" 가사를 넣는다. verses: 직전 가사가 있던 절 번호 집합(상태 유지).
    이음줄(멜리스마)로 음높이가 바뀌며 이어지는 음에 무엇을 부르는지 보이도록 하는 이 프로젝트의 표기 규칙.
    붙임줄로 이어진 뒷음은 호출하지 않음(build에서 제외) — 한 음이므로 가사 칸을 비워 둔다."""
    parts = tok.split()
    lyric = next((p for p in parts[2:] if p not in FLAGS), None)
    if parts[0] == "r":
        return tok
    if lyric is not None:
        verses.clear()
        verses.update(n for n, t in enumerate(lyric.split("/")) if t)
        return tok
    if not verses:  # 첫 가사 전(전주 등)에는 "-"를 넣지 않음
        return tok
    n = max(verses, default=0) + 1
    parts.insert(2, "/".join("-" if i in verses or not verses else "" for i in range(n)))
    return " ".join(parts)


def build(title, composer, fifths, measures, beats=4, beat_type=4, subtitle=None, per_line=4, breaks=None,
          time_symbol=None, spatium=1.75, vmargin=15, dash=True):
    """dash: 가사 없는 음표에 "-" 자동 기입, 붙임줄 뒷음 제외 (기본 켬, False로 끔)
    breaks: 새 줄을 시작할 마디 번호 목록 (주면 per_line 무시 — 원본 줄 배치 재현용)
    time_symbol: "common"(C) / "cut"(₵) — 박자표를 기호로 표시
    spatium: 오선 한 칸 크기(mm). 줄이면 음표·오선이 작아져 한 페이지에 더 들어감 (기본 1.75)
    vmargin: 상하 여백(mm). 한 장에 맞출 때 줄임 (제목 위치도 함께 올라감)"""
    alters = key_alters(fifths)
    HYPHEN.clear()
    bar_len = beats * DIV * 4 // beat_type
    out, tie, tup, verses = [], False, [0], set()
    for i, (line, chords, *opt) in enumerate(measures, 1):
        o = opt[0] if opt else {}
        chord_at = {p * U: c for p, c in chords}
        num = 0 if o.get("pickup") else i - (1 if measures[0][2:] and measures[0][2].get("pickup") else 0)
        m = f'<measure number="{num}"' + (' implicit="yes">' if o.get("pickup") else ">")
        if (i in breaks) if breaks else (i > 1 and per_line and i % per_line == 1):
            m += '<print new-system="yes"/>'
        if i == 1:
            sym_attr = f' symbol="{time_symbol}"' if time_symbol else ""
            m += (f"<attributes><divisions>{DIV}</divisions><key><fifths>{fifths}</fifths></key>"
                  f"<time{sym_attr}><beats>{beats}</beats><beat-type>{beat_type}</beat-type></time>"
                  "<clef><sign>G</sign><line>2</line></clef></attributes>")
        if o.get("time"):  # 박자 변경: {"time": (2, 4)} — 이 마디부터 적용
            tb, tt = o["time"]
            bar_len = tb * DIV * 4 // tt
            m += f"<attributes><time><beats>{tb}</beats><beat-type>{tt}</beat-type></time></attributes>"
        if "key" in o:  # 조 변경: {"key": 2} — 이 마디부터 조표 #2개(♭은 음수), 임시표 자동 적용도 함께 바뀜
            alters = key_alters(o["key"])
            m += f"<attributes><key><fifths>{o['key']}</fifths></key></attributes>"
        if o.get("repeat_start") or o.get("ending"):
            m += '<barline location="left">'
            m += '<bar-style>heavy-light</bar-style><repeat direction="forward"/>' if o.get("repeat_start") else ""
            if o.get("ending"):
                num = o["ending"][0]  # 정수 또는 "1, 2" (여러 번호 괄호 → "1.2.")
                label = "".join(f"{n.strip()}." for n in str(num).split(","))
                m += f'<ending number="{num}" type="start">{label}</ending>'
            m += "</barline>"
        if o.get("segno"):
            m += ('<direction placement="above"><direction-type><segno/></direction-type>'
                  '<sound segno="segno"/></direction>')
        if o.get("coda"):
            m += ('<direction placement="above"><direction-type><coda/></direction-type>'
                  '<sound coda="coda"/></direction>')
        if o.get("rehearsal"):  # 구간 표시(Intro, Verse 등) — 네모 상자 글씨
            m += (f'<direction placement="above"><direction-type><rehearsal enclosure="rectangle">'
                  f'{escape(o["rehearsal"])}</rehearsal></direction-type></direction>')
        if o.get("tempo"):  # 빠르기: tempo=100 (4분음표 기준)
            m += (f'<direction placement="above"><direction-type><metronome><beat-unit>quarter</beat-unit>'
                  f'<per-minute>{o["tempo"]}</per-minute></metronome></direction-type><sound tempo="{o["tempo"]}"/></direction>')
        if o.get("text"):
            m += (f'<direction placement="above"><direction-type><words>{escape(o["text"])}</words>'
                  '</direction-type></direction>')
        pos = 0
        toks = line.split(" | ")
        for k, tok in enumerate(toks):
            # 마디 끝에 두면 오른쪽 여백 밖으로 잘림 → dc_at(16분 위치) 음표 위, 없으면 마지막 음표 위
            if o.get("dc") and (pos == o["dc_at"] * U if "dc_at" in o else k == len(toks) - 1):
                m += (f'<direction placement="above"><direction-type><words font-style="italic">'
                      f'{escape(o["dc"])}</words></direction-type><sound dacapo="yes"/></direction>')
            if o.get("ds") and "ds_at" in o and pos == o["ds_at"] * U:  # 마디 끝 문구가 잘릴 때 그 음표 위로
                m += (f'<direction placement="above"><direction-type><words font-style="italic">'
                      f'{escape(o["ds"])}</words></direction-type><sound dalsegno="segno"/></direction>')
            if dash and not tie:  # 붙임줄로 이어진 뒷음은 "-" 없이 비워 둠
                tok = fill_dash(tok, verses)
            nx, tie, dur = note_xml(tok, tie, alters, tup)
            if "fine" in o and o["fine"] * U == pos:
                m += ('<direction placement="above"><direction-type><words font-style="italic">Fine</words>'
                      '</direction-type><sound fine="yes"/></direction>')
            for p in sorted(c for c in chord_at if pos <= c < pos + dur):
                m += harmony(chord_at.pop(p), p - pos)
            m += nx
            pos += dur
        assert o.get("pickup") or o.get("short") or pos == bar_len, f"measure {i}: {pos / U}/{bar_len / U} sixteenths"
        assert not chord_at, f"measure {i}: chord position not on a note start {chord_at}"
        if o.get("ds") and "ds_at" not in o:
            m += (f'<direction placement="above"><direction-type><words font-size="16" font-weight="bold">'
                  f'{escape(o["ds"])}</words></direction-type><sound dalsegno="segno"/></direction>')
        if o.get("repeat_end") or o.get("ending_end") or o.get("final") or o.get("double"):
            m += '<barline location="right">'
            m += ("<bar-style>light-heavy</bar-style>" if (o.get("repeat_end") or o.get("final"))
                  else "<bar-style>light-light</bar-style>" if o.get("double") else "")
            if o.get("ending_end"):
                num, typ = o["ending_end"]
                m += f'<ending number="{num}" type="{typ}"/>'
            m += '<repeat direction="backward"/>' if o.get("repeat_end") else ""
            m += "</barline>"
        out.append(m + "</measure>")
    work = f"<work><work-title>{escape(title)}</work-title></work>"
    # 부제는 <credit>으로만 전달 가능 (movement-title은 MuseScore가 제목으로 덮어씀)
    # 위치를 안 주면 페이지 하단에 겹쳐 찍힘 → A4(1200x1697 tenths, 7mm=40) 기준 상단에 배치
    k = 1.75 / spatium  # tenths 값은 1.75mm 기준 → 스케일에 맞게 환산
    t = lambda v: round(v * k)  # noqa: E731
    vm = vmargin * 40 / 7  # mm → tenths(1.75mm 기준)
    up = 85 - vm  # 여백 줄인 만큼 제목·부제·작곡가도 위로
    defaults = (f"<defaults><scaling><millimeters>{spatium * 4:g}</millimeters><tenths>40</tenths></scaling>"
                f"<page-layout><page-height>{t(1697)}</page-height><page-width>{t(1200)}</page-width>"
                f'<page-margins type="both"><left-margin>{t(57)}</left-margin><right-margin>{t(57)}</right-margin>'
                f"<top-margin>{t(vm)}</top-margin><bottom-margin>{t(vm)}</bottom-margin></page-margins>"
                "</page-layout></defaults>")  # 좌우 10mm·상하 15mm (지정 안 하면 0)
    credit_specs = (("title", title, t(600), t(1610 + up), "center", 24), ("subtitle", subtitle, t(600), t(1565 + up), "center", 14),
                    ("composer", composer, t(1143), t(1545 + up), "right", 10))
    credits = defaults + "".join(
        f'<credit page="1"><credit-type>{kind}</credit-type><credit-words default-x="{x}" default-y="{y}" '
        f'justify="{just}" valign="top" font-size="{size}">{escape(text)}</credit-words></credit>'
        for kind, text, x, y, just, size in credit_specs if text)
    ident = (f'<identification><creator type="composer">{escape(composer)}</creator></identification>'
             if composer else "")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" '
            '"http://www.musicxml.org/dtds/partwise.dtd">\n'
            f'<score-partwise version="3.1">{work}{ident}{credits}'
            '<part-list><score-part id="P1"><part-name print-object="no">Voice</part-name></score-part></part-list>'
            '<part id="P1">' + "".join(out) + "</part></score-partwise>\n")
