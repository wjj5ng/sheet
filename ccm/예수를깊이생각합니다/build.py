"""예수를 깊이 생각합니다 (잔치공동체 / 천주영) — 원본 이미지 직접 전사.

원본: originals/예수를깊이생각합니다.png (773x1093). ©2022, 잔치공동체, All Right Reserved.
E장조 4/4, 37마디: 전주(1~4) · 지으신(5~14) · 𝄋 무례한(15~24) · 도돌이 오-예수님(25~29, 1·2번 괄호) · 다 갚을(30~37, D.S.).
25~27마디는 2절(26마디 "용서-가"만 다름). 렌더: render.sh ... --style style.mss (세뇨 기호 확대).
붙임줄 뒷음의 원본 "-"는 프로젝트 표기 규칙에 따라 비워 둠.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

INTRO_A = ("r 16", [(0, "E"), (8, "Am/E")])
INTRO_B = ("r 16", [(0, "Am/E"), (8, "E")])
LONG = ("E4 12 | r 4", [(0, "Am/E"), (8, "E")])
HEAD = [(0, "E"), (8, "Am/E")]
NATURE = "F#4 2 | G#4 2 | F#4 1 | E4 1"
YESU = "Cn4 2 수 | E4 2 를 | r 2 | E4 2 깊 | F#4 4 이 | F#4 2 생 | G#4 2 각"
HAP = "F#4 2 합 | E4 1 니 | E4 1 다 ~ | E4 4 | r 8"
DA = "F#4 2 {} | G#4 2 {} | F#4 2 {} | E4 2 {}"

M = [
    # 1~4 전주
    INTRO_A, INTRO_B, INTRO_A, INTRO_B,
    # 5~8
    ("B3 2 지 | E4 2 으 | E4 4 신 | F#4 2 나 | G#4 2 무 | F#4 1 위 | E4 1 에 | E4 2 서 ~", HEAD),
    LONG,
    ("B3 2 마 | E4 2 지 | E4 4 막 | F#4 2 숨 | G#4 2 을 | F#4 1 쉬 | E4 1 신 | E4 2 분 ~", HEAD),
    LONG,
    # 9~12
    ("C#4 2 눈 | A4 2 물 | A4 4 도 | Cn4 2 고 | A4 2 통 | A4 4 도", [(0, "F#m7"), (8, "F#m7(b5)")]),
    ("B3 2 죽 | G#4 2 음 | G#4 4 도 | G#4 2 우 | F#4 1 리 | G#4 1 위 ~ | G#4 1 | B4 3 해", [(0, "E/G#"), (8, "C#m7")]),
    ("F#4 2 견 | E4 1 디 | E4 1 신 ~ | E4 8 | r 2 | E4 2 예", [(0, "F#m7")]),
    (YESU, [(0, "Am")]),
    # 13~14
    (HAP, [(0, "E"), (8, "Am/E")]),
    INTRO_B,
    # 15~18
    ("B3 2 무 | E4 2 례 | E4 4 한 | F#4 2 함 | G#4 2 성 | F#4 1 속 | E4 1 에 | E4 2 서 ~", HEAD, {"segno": True}),
    LONG,
    ("B3 2 홀 | E4 2 로 ~ | E4 4 | F#4 2 고 | G#4 2 요 | F#4 1 하 | E4 1 신 | E4 2 분 ~", HEAD),
    LONG,
    # 19~22
    ("C#4 2 죄 | A4 1 인 | A4 1 오 ~ | A4 2 | G#4 1 라 | G#4 1 부 ~ | G#4 2 | F#4 1 르 | F#4 1 신 ~ | F#4 4",
     [(0, "F#m7"), (8, "F#m7(b5)")]),
    ("G#4 2 원 | F#4 1 수 | G#4 1 도 ~ | G#4 2 | G#4 1 포 | B4 1 기 | F#4 2 않 | E4 2 으 | D#4 2 시 | E4 2 는 ~",
     [(0, "E/G#"), (8, "C#m7")]),
    ("E4 12 | r 2 | E4 2 예", [(0, "F#m7")]),
    (YESU, [(0, "Am")]),
    # 23~24
    (HAP, [(0, "E"), (8, "Am/E")]),
    INTRO_B,
    # 25~29
    ("E4 4 오 | F#4 4 | G#4 2 예 | B4 1 수 | B4 1 님 ~ | B4 4", [(0, "E"), (4, "F#m"), (8, "E/G#")],
     {"repeat_start": True}),
    ("G#4 2 당 | B4 1 신 | B4 1 의 ~ | B4 2 | G#4 1 사/용 | F#4 1 랑/서 ~ | F#4 1 | E4 3 이/가 ~ | E4 4", [(0, "AM9")]),
    ("C#5 4 얼 | B4 4 마 | G#4 4 나 | F#4 1 큰 ( | E4 1 ) | E4 2 지 ~", [(0, "C#m"), (4, "B"), (8, "E/G#")]),
    ("E4 12 | r 4", [(0, "A")], {"ending": (1, "start"), "ending_end": (1, "stop"), "repeat_end": True}),
    ("E4 8 | F#4 2 생 | G#4 2 각 | F#4 2 합 | E4 2 니", [(0, "A")],
     {"ending": (2, "start"), "ending_end": (2, "discontinue")}),
    # 30~33
    ("E4 8 다 | " + DA.format("갚", "을", "수", "없"), [(0, "F#m7")]),
    ("E4 8 는 | " + DA.format("은", "혜", "주", "신"), [(0, "E/G#")]),
    ("E4 12 주 | r 4", [(0, "A")]),
    ("r 8 | F#4 2 아 ( | G#4 2 ) | F#4 2 름 | E4 2 답", []),
    # 34~37
    ("E4 8 다 | " + DA.format("당", "신", "의", "사"), [(0, "F#m7")]),
    ("E4 8 랑 | " + DA.format("노", "래", "합", "니"), [(0, "E/G#")]),
    ("E4 12 다 | r 4", [(0, "A")]),
    ("r 16", [], {"ds": "D.S.", "ds_at": 0, "final": True}),
]

if __name__ == "__main__":
    out = Path(__file__).with_name("예수를깊이생각합니다.musicxml")
    out.write_text(build("예수를 깊이 생각합니다", "", 4, M, breaks=[5, 9, 13, 15, 19, 23, 25, 30, 34], spatium=1.6), encoding="utf-8")
    print(out)
