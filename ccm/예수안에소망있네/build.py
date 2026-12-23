"""예수 안에 소망 있네 (Stuart Townend & Keith Getty) — 원본 이미지 직접 전사.

원본: originals/예수안에소망있네-1.png, originals/예수안에소망있네-2.png
D장조 3/4 (마디 25·32는 4/4), 마디 27부터 E♭장조. 49마디, 3절.
반복: 처음부터 마디 17까지 (1·2번 괄호 = 마디 17, 3번 괄호 = 마디 18).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402


def m(notes, *verses):
    """음표(가사 없는 토큰 목록)에 절별 가사(공백 구분)를 붙인다."""
    cols = [v.split() for v in verses]
    out, i = [], 0
    for tok in notes.split(" | "):
        if not tok.startswith("r "):
            assert all(i < len(c) for c in cols), (notes, verses)
            p, d, *flags = tok.split()
            tok = " ".join([p, d, "/".join(c[i] for c in cols), *flags])
            i += 1
        out.append(tok)
    assert all(len(c) == i for c in cols), (notes, verses)
    return " | ".join(out)


# ── 절 (D장조) ──
PICKUP = "r 6 | A3 2 | B3 3 | D4 1"
ANSWER = "D4 4 | r 2 | A3 2 | B3 2 | D4 2"
LONG = "E4 4 | r 4 | F#4 2 | E4 1 | D4 1"
CADENCE = "B3 2 | F#4 2 | E4 6 | D4 2"
CUE = "D4 4 | r 2 | A3 2 | B3 3 | D4 1"

# ── 후렴 (E♭장조) ──
E_CUE = "r 2 | Bb3 2 | C4 3 | Eb4 1"
E_ANSWER = "Eb4 4 | r 2 | Bb3 2 | C4 2 | Eb4 2"
E_LONG = "F4 4 | r 4 | G4 2 | F4 1 | Eb4 1"
E_CADENCE = "C4 2 | G4 2 | F4 6 | Eb4 2"

G0 = [(0, "G"), (2, "D/F#"), (4, "Em7"), (10, "G/A")]
AB = [(0, "Ab"), (2, "Eb/G"), (4, "Fm7"), (10, "Ab/Bb")]

MEASURES = [
    (m(PICKUP, "예 수 안", "완 전 하", "죽 임 당"), [(0, "D"), (8, "G")]),
    (m(ANSWER, "에 소 망 있", "신 하 나 님", "한 세 상 의"), [(0, "D"), (8, "G")]),
    (m(LONG, "네 내 빛 과", "이 우 리 와", "빛 어 둠 속"), [(0, "A"), (8, "D/F#")]),
    (m(CADENCE, "힘 나 의 노", "같 이 되 셨", "에 누 이 셨"), G0),
    (m(CUE, "래 환 란 중", "네 주 사 랑", "네 영 광 스"), [(0, "D"), (8, "G")]),
    (m(ANSWER, "에 도 우 시", "과 그 공 의", "런 그 이 날"), [(0, "D"), (8, "G")]),
    (m(LONG, "는 주 나 의", "로 세 상 을", "에 무 덤 에"), [(0, "A"), (8, "D/F#")]),
    (m(CADENCE, "견 고 한 반", "구 원 하 셨", "서 부 활 했"), G0),
    (m("D4 4 | r 2 | D4 2 | F#4 2 | A4 2", "석 크 신 사", "네 십 자 가", "네 승 리 하"), [(0, "D"), (8, "D/F#")]),
    (m("B4 4 | r 2 | B4 2 | A4 2 | F#4 2", "랑 크 신 평", "에 주 달 리", "신 우 리 주"), [(0, "G"), (8, "D")]),
    (m("E4 4 | r 2 | D4 2 | D5 2 | C#5 2", "화 두 렴 에", "사 그 진 노", "님 원 수 들"), [(0, "Asus4"), (6, "A"), (8, "D/F#")]),
    (m("B4 4 | r 2 | B4 2 | A4 2 | F#4 2", "서 날 건 지", "를 거 두 셨", "을 물 리 쳤"), [(0, "G"), (8, "Bm7")]),
    (m("E4 4 | r 2 | A3 2 | B3 3 | D4 1", "네 내 위 로", "네 내 모 든", "네 나 주 의"), [(0, "Asus4"), (6, "A"), (8, "G")]),
    (m(ANSWER, "자 내 모 든", "죄 담 당 하", "것 주 나 의"), [(0, "D"), (8, "G")]),
    (m(LONG, "것 주 사 랑", "신 주 은 혜", "것 주 보 혈"), [(0, "A"), (8, "D/F#")]),
    (m(CADENCE, "안 에 서 리", "안 에 살 리", "안 에 살 리"), G0),
    (m("D4 8 | r 4", "라", "라", "(라)"), [(0, "D")],
     {"ending": ("1, 2", "start"), "ending_end": ("1, 2", "stop"), "repeat_end": True}),
    (m("D4 12 ~", "-라"), [(0, "D")], {"ending": (3, "start"), "ending_end": (3, "stop")}),
    ("D4 4 | r 4 | A4 4 굳", []),
    (m("A4 2 | A4 2 | A4 4 | A4 4", "건 한 반 석"), [(0, "D")]),
    (m("B4 2 | B4 2 | B4 4 | B4 4", "이 시 니 그"), [(0, "G")]),
    (m("A4 2 | F#4 2 | F#4 4 | D4 4", "위 에 내 가"), [(0, "Bm7")]),
    (m("F#4 2 | F#4 2 | E4 4 | A3 4", "서 리 라 그"), [(0, "G"), (4, "A")]),
    (m("D4 2 | D4 2 | D4 4 | F#4 4", "위 에 내 가"), [(0, "Bm7"), (4, "G")]),
    ("E4 2 서 | E4 2 리 | D4 12 라 ~", [(0, "A"), (4, "D")], {"time": (4, 4)}),
    ("D4 4 | r 4 | A4 4 굳", [], {"time": (3, 4), "double": True}),
    (m("Bb4 2 | Bb4 2 | Bb4 4 | Bb4 4", "건 한 반 석"), [(0, "Eb")], {"key": -3}),
    (m("C5 2 | C5 2 | C5 4 | C5 4", "이 시 니 그"), [(0, "Ab")]),
    (m("Bb4 2 | G4 2 | G4 4 | Eb4 4", "위 에 내 가"), [(0, "Cm7")]),
    (m("G4 2 | G4 2 | F4 4 | Bb3 4", "서 리 라 그"), [(0, "Ab"), (4, "Bb")]),
    (m("Eb4 2 | Eb4 2 | Eb4 4 | G4 4", "위 에 내 가"), [(0, "Cm7"), (4, "Ab")]),
    ("F4 2 서 | F4 2 리 | Eb4 12 라 ~", [(0, "Bb"), (4, "Eb")], {"time": (4, 4)}),
    ("Eb4 4 - | " + m(E_CUE, "주 예 수"), [(8, "Ab")], {"time": (3, 4)}),
    (m(E_ANSWER, "의 능 력 으"), [(0, "Eb"), (8, "Ab")]),
    (m(E_LONG, "로 내 속 에"), [(0, "Bb"), (8, "Eb/G")]),
    (m(E_CADENCE, "두 려 움 없"), AB),
    (m("Eb4 4 | " + E_CUE, "네 나 의 사"), [(0, "Eb"), (8, "Ab")]),
    (m(E_ANSWER, "는 모 든 순"), [(0, "Eb"), (8, "Ab")]),
    (m(E_LONG, "간 주 께 서"), [(0, "Bb"), (8, "Eb/G")]),
    (m(E_CADENCE, "다 스 리 시"), AB),
    (m("Eb4 4 | r 2 | Eb4 2 | G4 2 | Bb4 2", "네 어 느 것"), [(0, "Eb"), (8, "Eb/G")]),
    (m("C5 4 | r 2 | C5 2 | Bb4 2 | G4 2", "도 주 손 에"), [(0, "Ab"), (8, "Eb")]),
    (m("F4 4 | r 2 | Eb4 2 | Eb5 2 | D5 2", "서 날 빼 앗"), [(0, "Bbsus4"), (6, "Bb"), (8, "Eb/G")]),
    (m("C5 4 | r 2 | C5 2 | Bb4 2 | G4 2", "지 못 하 리"), [(0, "Ab"), (8, "Cm7")]),
    (m("F4 4 | " + E_CUE, "라 주 오 실"), [(0, "Bbsus4"), (6, "Bb"), (8, "Ab")]),
    (m(E_ANSWER, "날 기 다 리"), [(0, "Eb"), (8, "Ab")]),
    (m(E_LONG, "며 주 능 력"), [(0, "Bb"), (8, "Eb/G")]),
    (m(E_CADENCE, "안 에 서 리"), AB),
    (m("Eb4 8 | r 4", "라"), [(0, "Eb")], {"final": True}),
]

if __name__ == "__main__":
    xml = build("예수 안에 소망 있네", "", 2, MEASURES, beats=3,
                breaks=[5, 9, 13, 18, 23, 27, 33, 37, 41, 45])  # 원본 줄 배치
    Path(__file__).with_name("예수안에소망있네.musicxml").write_text(xml, encoding="utf-8")
