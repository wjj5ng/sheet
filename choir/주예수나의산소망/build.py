"""주 예수 나의 산 소망 (레위지파 합창) — 원본 이미지 직접 전사, 합창 총보 1~105마디.

원본: originals/주예수나의산소망-01.png ~ -10.png (총보 30쪽, 한 장에 3쪽씩; -01은 예전 원본 주예수나의산소망.png와 같음).
만들기: uv run --no-project build.py → render.sh ... --style style.mss(가사 19pt·가사 아래 여백·페이지 채움) → uv run --no-project build.py --title-box <곡>.mscz
(제목 틀 자동 크기 끄고 높이 4sp로 줄여 제목과 첫 줄 사이 공백 축소).
보표 구성(원본 그대로): 1) 선율 2) 높은음자리 합창(S/A) 3) 낮은음자리 합창(T/B) — 2·3은 괄호로 묶음, 4·5) 피아노.
원본에서 비어 있는 마디(쉼표 표시 없음)는 보이지 않는 쉼표(x)로 채움. 줄 배치는 원본과 같게 BREAKS로 고정.

토큰: "음[+음…] 길이 [가사] [플래그]", 토큰 구분 " | ", 한 보표 두 성부는 "윗성부 || 아랫성부".
  음: Db4, Gn4(제자리표), r(쉼표), x(보이지 않는 쉼표). 길이: 16분음표 단위, 셋잇단은 뒤에 t(2t=셋잇단 8분, 1t=셋잇단 16분).
  플래그: ~ 붙임줄, ( ) 이음줄, > 악센트, . 스타카토, trem 두 음 트레몰로(연속 두 음표에 붙임).
  이음줄 안에서 가사 없는 음에는 "-"를 자동 기입(멜리스마 표기), 붙임줄로 이어진 뒷음은 비워 둠.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import key_alters  # noqa: E402

TITLE = "주 예수 나의 산 소망"
FIFTHS = -5
NBARS = 105
U = 3
DIV = 4 * U
BAR = 16 * U
TYPES = {1: ("16th", 0), 2: ("eighth", 0), 3: ("eighth", 1), 4: ("quarter", 0),
         6: ("quarter", 1), 8: ("half", 0), 12: ("half", 1), 16: ("whole", 0)}
FLAGS = {"~", "(", ")", ">", ".", "trem", "]"}
ALT = key_alters(FIFTHS)
E = "x 16"  # 빈 마디 (보이지 않는 쉼표)
PAGES = {13, 26, 38, 48, 57, 67, 79, 88, 97}  # 원본 쪽 나눔 (쪽마다 3줄)
BREAKS = {5, 9, 13, 17, 22, 26, 30, 34, 38, 42, 45, 48, 51, 54, 57, 60, 63, 67, 71, 75, 79, 82, 85, 88, 91, 94, 97, 100, 103}
DOUBLE = {21, 84, 91}  # 겹세로줄

# ── 1) 선율 ──
MEL = {
    5: "r 8 | r 2 | Db4 2 깊 | Db4 2 은 | F4 2 절",
    6: "F4 4 망 | F4 4 의 ~ | F4 2 | Db4 2 수 | Eb4 2 렁 | F4 2 가",
    7: "F4 3 운 ( | Eb4 1 ) | Eb4 4 데 | r 2 | Db4 2 주 | F4 2 님 | Ab4 2 께",
    8: "Bb4 3 닿 | Bb4 1 을 | Bb4 4 수 ~ | Bb4 2 | Ab4 2 없 | Ab4 3 던 | F4 1 우",
    9: "Eb4 8 리 | r 2 | Db4 2 어 | Db4 2 둔 | F4 2 밤",
    10: "F4 4 중 | F4 4 에 ~ | F4 2 | Db4 2 하 | Eb4 2 늘 | F4 2 을",
    11: "F4 3 향 ( | Eb4 1 ) | Eb4 4 해 | r 2 | Db4 2 주 | F4 2 의 | Eb4 1 이 ( | Db4 1 )",
    12: "Db4 4 름 ~ | Db4 2 | F4 2 나 | Eb4 4 부 ~ | Eb4 2 | Db4 1 를 | Db4 1 때 ~",
}
MEL.update({
    13: "Db4 8 | r 2 | Db4 2 어 | F4 2 둠 | Ab4 2 을",
    14: "Bb4 4 뚫 | Bb4 4 고 ~ | Bb4 2 | Bb4 2 오 | Bb4 2 신 | Ab4 2 주",
    15: "Ab4 3 사 ( | F4 1 ) | F4 4 랑 | r 2 | Bb4 2 나 | Bb4 2 의 | Ab4 2 절",
    16: "Ab4 4 망 | F4 4 거 | Gb4 4 두 | F4 4 셨",
    17: "Eb4 8 네 | r 2 | Db4 2 주 | Db4 2 님 | Eb4 1 의 ( | F4 1 )",
    18: "F4 4 공 | F4 4 로 ~ | F4 2 | Db4 2 다 | Eb4 2 이 | F4 2 루",
    19: "F4 3 셨 ( | Eb4 1 ) | Eb4 4 네 | r 4 | F4 2 주 | Eb4 1 예 ( | Db4 1 )",
    20: "Db4 4 수 ~ | Db4 2 | F4 1 나 | F4 1 의 | F4 4 산 | Eb4 3 소 ( | Db4 1 )",
    21: "Db4 12 망 | r 4",
    47: "r 4 | Gb4 2 할 | Ab4 1 렐 | Ab4 1 루 ~ | Ab4 1 | F4 3 야 | r 4",
    48: "r 8 | Bb4 2 주 | Ab4 2 를 | F4 2 찬 | Ab4 2 양",
    49: "Bb4 4 하 | Ab4 4 여 | F4 8 라",
    52: "r 8 | Db5 2 구 | C5 2 원 | Bb4 2 있 | Ab4 2 도",
    53: "Bb4 6 다 | Bb4 1 주 | Bb4 1 님 | Ab4 8 께",
    54: "r 8 | r 4 | r 2 | Db5 1 찬 | Db5 1 양 ~",
    55: "Db5 16",
    56: "r 8 | Db5 3 나 | Db5 1 의 | Db5 2 소 ( | C5 1 ) | Db5 1 망 ~",
    57: "Db5 16",
    58: "r 8 | C5 2 자 | Db5 2 유 | C5 2 케 | Bb4 1 하 | Ab4 1 셨",
    59: "Bb4 8 도 | Ab4 8 다",
    60: "Eb5 6 워 ( | Eb5 1t | Db5 1t | C5 1t | Db5 4 ) | Db5 2 주 | C5 2 예",
    61: "Db5 6 수 | Db5 1 나 | Db5 1 의 | Db5 4 산 | Eb5 4 소",
    62: "Db5+F5 16 망",
    81: "r 4 | Db5 2t 주 | Db5 2t 예 | Db5 2t 수 ~ | Db5 8 ~",
    82: "Db5 8 | r 8",
    84: "Db5 2t 할 | Db5 2t 렐 | Db5 2t 루 | Db5 4 야 ~ | Db5 8",
    86: "r 8 | Db5 2 찬 | C5 2 양 | Bb4 2 하 | Ab4 2 여",
    87: "Bb4 8 라 ( | Ab4 8 )",
    92: "r 4 | Db5 2t 할 | Db5 2t 렐 | Db5 2t 루 | Db5 8 야",
    93: "r 4 | Db5 2t 할 | C5 2t 렐 | Bb4 2t 루 | Ab4 8 야",
    94: "r 8 | Bb4 2 찬 | Bb4 2 양 | Db5 2 하 | C5 2 여",
    95: "Bb4 4 라 ( | Bb4 1 | Ab4 1 | Db5 1 | Eb5 1 | Db5 8 )",
    98: "r 8 | Db5 2 구 | C5 2 원 | Bb4 2 있 | Ab4 2 도",
    99: "Bb4 8 다 ( | Ab4 8 )",
    102: "r 4 | C5 2 주 | Db5 2 님 | Bb4 8 은",
    103: "r 6 | Db5 1 나 | Db5 1 의 | Db5 4 산 | C5 3 소 ( | Db5 1 )",
    104: "Db5 16 망",
})

# ── 2) 높은음자리 합창 (S/A) ──
SA = {
    13: "r 8 | r 2 | Db4 2 어 | F4 2 둠 | F4 2 을",
    14: "Gb4 4 뚫 | Gb4 4 고 ~ | Gb4 2 | Gb4 2 오 | Gb4 2 신 | F4 2 주",
    15: "F4 3 사 ( | Db4 1 ) | Db4 4 랑 | r 2 | Gb4 2 나 | Gb4 2 의 | F4 2 절",
    16: "F4 4 망 | Db4 4 거 | Db4 4 두 | Db4 4 셨",
    17: "Db4 8 네 ( | C4 2 ) | Db4 2 주 | Db4 2 님 | C4 2 의",
    18: "Db4 4 공 | Db4 4 로 ~ | Db4 2 | Bb3 2 다 | C4 2 이 | Db4 2 루",
    19: "Db4 3 셨 ( | C4 1 ) | C4 4 네 | r 4 | Db4 2 주 | C4 2 예",
    20: "Bb3 4 수 ~ | Bb3 2 | Db4 1 나 | Db4 1 의 | Db4 4 산 | C4 4 소",
    21: "Db4 12 망 | r 4",
    22: "r 8 | r 2 | Db4 2 그 | Db4 2 누 | F4 2 가",
    23: "F4 4 주 | F4 4 의 ~ | F4 2 | Db4 2 자 | Eb4 2 비 | F4 2 를",
    24: "F4 3 알 ( | Eb4 1 ) | Eb4 4 아 | r 2 | Db4 2 한 | F4 2 없 | Ab4 2 는",
    25: "Bb4 4 은 | Bb4 4 혜 ~ | Bb4 2 | Ab4 2 측 | Ab4 3 량 | F4 1 할",
    26: "Eb4 8 까 | r 2 | Db4 2 영 | Db4 2 광 | F4 2 을",
    27: "F4 4 떠 | F4 4 나 ~ | F4 2 | Db4 2 이 | Eb4 2 땅 | F4 2 에",
    28: "F4 3 오 ( | Eb4 1 ) | Eb4 4 사 | r 2 | Db4 2 죄 | F4 2 를 | Eb4 1 지 ( | Db4 1 )",
    29: "Db4 6 신 | F4 2 구 | F4 4 주 | Eb4 3 예 ( | Db4 1 )",
    30: "Db4 8 수 | r 2 | Db4 2 주 | F4 2 의 | Ab4 2 십",
    31: "Bb4 4 자 | Bb4 4 가 ~ | Bb4 2 | Bb4 2 내 | Bb4 2 게 | Ab4 2 말",
    32: "Ab4 3 하 ( | F4 1 ) | F4 4 네 | r 2 | Bb4 2 영 | Bb4 2 원 | Ab4 2 히",
    33: "Ab4 4 난 | F4 4 용 | Gb4 4 서 | F4 4 됐",
    34: "Eb4 8 네 | r 2 | Db4 2 아 | Db4 2 름 | Eb4 1 다 | F4 1 우",
    35: "F4 4 신 | F4 4 왕 ~ | F4 2 | Ab4 2 나 | Ab4 2 는 | F4 2 주",
    36: "F4 3 의 ( | Eb4 1 ) | Eb4 4 것 | r 4 | F4 2 그 | Eb4 1 리 ( | Db4 1 )",
    37: "Db4 2 스 | Db4 2 도 ~ | Db4 2 | F4 1 나 | F4 1 의 | F4 4 산 | Eb4 3 소 ( | Db4 1 )",
    38: "Db4 8 망 | r 4 | F4+Db5 2 할 | Ab4+C5 2 렐",
    39: "Gb4+Bb4 4 루 ~ ( | Gb4+Bb4 3 | F4+Ab4 1 ) | F4+Ab4 4 야 | F4+Ab4 2 주 | F4+Db5 2 를",
    40: "Eb4+C5 2 찬 | Eb4+C5 2 양 | Eb4+C5 2 하 | F4+Db5 2 여 | F4+Db5 2 라 | r 2 | Bb4+Db5 2 할 | Ab4+C5 2 렐",
    41: "Gb4+Bb4 4 루 ~ ( | Gb4+Bb4 3 | F4+Ab4 1 ) | F4+Ab4 4 야 | F4+Ab4 2 자 | F4+Db5 2 유",
    42: "Eb4+C5 2 케 | Eb4+C5 2 하 | Eb4+C5 2 셨 | F4+Db5 2 도 | F4+Db5 2 다 | r 2 | Bb4+Db5 2 죄 | Ab4+C5 2 의",
    43: "Gb4+Bb4 2 저 | Gb4+Bb4 2 주 | Gb4+Bb4 2 끊 | Bb4+Db5 2 으 | Ab4+Db5 4 신 | Ab4+Db5 2 주 | Ab4+Db5 2 께",
    44: "Ab4+Eb5 2 구 | Ab4+F5 2 원 | Ab4+Eb5 2 있 | Ab4+Db5 2 도 | Bb4+Db5 2 다 | r 2 | Bb4+Db5 2 주 | Ab4+C5 2 예",
    45: "Db5 6 수 | Db5 1 나 | Db5 1 의 | Db5 4 산 | C5 3 소 ( | Db5 1 ) || Gb4 6 | Gb4 1 | Gb4 1 | Gb4 4 | Gb4 4",
    46: "F4+Db5 8 망 | r 4 | Ab4+Db5 2 할 | Ab4+C5 2 렐",
    47: "Bb4 4 루 ~ ( | Bb4 3 | Ab4 1 ) | Ab4 4 야 | Ab4 2 주 | Db5 2 를 || Gb4 8 | F4 4 | F4 2 | Ab4 2",
    48: "Ab4+C5 2 찬 | Ab4+C5 2 양 | Ab4+C5 2 하 | Ab4+C5 1 여 ( | Bb4+Db5 1 ) | Bb4+Db5 2 라 | r 2 | Bb4+Db5 2 할 | Ab4+C5 2 렐",
    49: "Bb4 4 루 ~ ( | Bb4 3 | Ab4 1 ) | Ab4 4 야 | Ab4 2 자 | Db5 2 유 || Gb4 8 | F4 4 | F4 2 | Ab4 2",
    50: "Ab4+C5 2 케 | Ab4+C5 2 하 | Ab4+C5 2 셨 | Ab4+C5 1 도 ( | Bb4+Db5 1 ) | Bb4+Db5 2 다 | r 2 | Bb4+Db5 2 죄 | Ab4+C5 2 의",
    51: "Gb4+Bb4 2 저 | Gb4+Bb4 2 주 | Gb4+Bb4 2 끊 | Bb4+Db5 2 으 | Ab4+Db5 4 신 | Ab4+Db5 2 주 | Ab4+Db5 2 께",
    52: "C5+Eb5 2 구 | Db5+F5 2 원 | C5+Eb5 2 있 | Bb4+Db5 2 도 | Bb4+Db5 2 다 | r 2 | Bb4+Db5 2 주 | Ab4+C5 2 예",
    53: "Db5 6 수 | Db5 1 나 | Db5 1 의 | Db5 4 산 | C5 3 소 ( | Db5 1 ) || Bb4 6 | Bb4 1 | Bb4 1 | Ab4 4 | Ab4 4",
    54: "Ab4+Db5 16 망",
    55: "r 4 | Gb4+Bb4 4 워 ( | F4+Ab4 4 | Ab4+Db5 4 )",
    56: "Ab4+C5 2 찬 | Ab4+C5 2 양 | Ab4+C5 2 하 | Ab4+C5 1 여 ( | Bb4+Db5 1 ) | Bb4+Db5 4 라 | r 4",
    57: "r 4 | Gb4+Bb4 4 워 ( | F4+Ab4 4 | Ab4+Db5 4 )",
    58: "Ab4+C5 2 자 | Ab4+C5 2 유 | Ab4+C5 2 주 | Ab4+C5 1 셨 ( | Bb4+Db5 1 ) | Bb4+Db5 4 네 | r 4",
    59: "r 4 | Gb4+Bb4 4 워 ( | F4+Ab4 4 | Ab4+Db5 4",
    60: "Ab4+C5 8 | Bb4+Db5 2 ) | r 2 | Bb4+Db5 2 주 | Ab4+C5 2 예",
    61: "Db5 6 수 | Db5 1 나 | Db5 1 의 | Db5 4 산 | C5 3 소 ( | Db5 1 ) || Bb4 6 | Bb4 1 | Bb4 1 | Ab4 4 | Ab4 4",
    62: "Ab4+Db5 16 망",
    71: "r 8 | r 2 | Db4 2 이 | Db4 2 제 | Db4+F4 2 사",
    72: "Db4+F4 4 망 | Db4+F4 4 의 ~ | Db4+F4 2 | Db4 2 무 | C4+Eb4 2 덤 | Db4+F4 2 이",
    73: "Db4+F4 3 더 ( | C4+Eb4 1 ) | C4+Eb4 4 는 | r 2 | Db4 2 우 | F4+Db5 2 리 | Ab4+C5 2 를",
    74: "Gb4+Bb4 4 주 | Gb4+Bb4 4 장 ~ | Gb4+Bb4 2 | Bb4+Db5 2 할 | Bb4+Db5 3 수 | C5+Eb5 1 없",
    75: "C5+Eb5 8 네 | r 2 | Ab4+Db5 2 유 | Ab4+Db5 2 다 | Db5+F5 2 의",
    76: "Db5+F5 4 사 > | Db5+F5 4 자 > ~ | Db5+F5 2 | Ab4+Db5 2 위 | C5+Eb5 2 엄 | Db5+F5 2 찬",
    77: "Db5+F5 3 포 ( | C5+Eb5 1 ) | C5+Eb5 4 효 | r 4 | Db5+F5 2 사 | C5+Eb5 1 망 ( | Bb4+Db5 1 )",
    78: "Bb4+Db5 4 이 | Bb4+Db5 2 무 | Db5+F5 2 너 | Db5+F5 4 졌 | C5+Eb5 3 도 ( | Ab4+Db5 1 )",
    79: "Ab4+Db5 8 다 | r 4 | Db5+F5 2 사 | C5+Eb5 1 망 ( | Bb4+Db5 1 )",
    80: "Bb4+Db5 4 이 | Bb4+Db5 2 무 | Db5+F5 2 너 | Db5+F5 4 졌 | C5+Eb5 3 도 ( | Bb4+Db5 1 )",
    81: "Bb4+Db5 8 다 | r 4 | Db5+F5 2 주 | C5+Eb5 1 예 ( | Bb4+Db5 1 )",
    82: "Bb4+Db5 4 수 . | Bb4+Db5 2 승 | Db5+F5 2 리 | Db5+F5 4 하 | C5+Eb5 3 셨 > ( | Ab4+Db5 1 )",
    83: "Ab4+Db5 16 네 ~",
    84: "Ab4+Db5 8 | r 4 | Ab4+Db5 2 할 | Ab4+C5 2 렐",
    85: "Bb4 4 루 ~ ( | Bb4 3 | Ab4 1 ) | Ab4 4 야 | Ab4 2 주 | Db5 2 를 || Gb4 8 | F4 4 | F4 2 | Ab4 2",
    86: "Ab4+C5 2 찬 | Ab4+C5 2 양 | Ab4+C5 2 하 | Ab4+C5 1 여 ( | Bb4+Db5 1 ) | Bb4+Db5 2 라 | r 2 | Bb4+Db5 2 할 | Ab4+C5 2 렐",
    87: "Bb4 4 루(워) ~ ( | Bb4 3 | Ab4 1 ) | Ab4 2 야 | r 2 | Ab4 2 자 | Db5 2 유 || Gb4 8 | F4 2 | x 2 | F4 2 | Ab4 2",
    88: "Ab4+C5 2 케 | Ab4+C5 2 하 | Ab4+C5 2 셨 | Ab4+C5 1 도 ( | Bb4+Db5 1 ) | Bb4+Db5 2 다 | r 2 | Bb4+Db5 2 죄 | Ab4+C5 2 의",
    89: "Gb4+Bb4 2 저 | Gb4+Bb4 2 주 | Gb4+Bb4 2 끊 | Ab4+Db5 2 으 | Ab4+Db5 4 신 | Ab4+Db5 2 주 | Ab4+Db5 2 께",
    90: "C5+Eb5 2 구 | Db5+F5 2 원 | C5+Eb5 2 있 | Bb4+Db5 2 도 | Bb4+Db5 2 다 | r 2 | Bb4+Db5 2 주 | Ab4+C5 2 예",
    91: "Db5 4 수 ~ | Db5 2 | Db5 1 나 | Db5 1 의 | Db5 4 산 | C5 3 소 ( | Db5 1 ) || Bb4 4 ~ | Bb4 2 | Bb4 1 | Bb4 1 | Ab4 4 | Ab4 4",
    92: "Ab4+Db5 8 망 | r 4 | Ab4+Db5 2 할 | Ab4+C5 2 렐",
    93: "Bb4 4 루 ~ ( | Bb4 3 | Ab4 1 ) | Ab4 4 야 | Ab4 2 주 | Db5 2 를 || Gb4 8 | F4 4 | F4 2 | Ab4 2",
    94: "Ab4+C5 2 찬 | Ab4+C5 2 양 | Ab4+C5 2 하 | Ab4+C5 1 여 ( | Bb4+Db5 1 ) | Bb4+Db5 2 라 | r 2 | Bb4+Db5 2 할 | Ab4+C5 2 렐",
    95: "Bb4 4 루(워) ~ ( | Bb4 3 | Ab4 1 ) | Ab4 4 야 | Ab4 2 자 | Db5 2 유 || Gb4 8 | F4 4 | F4 2 | Ab4 2",
    96: "Ab4+C5 2 케 | Ab4+C5 2 하 | Ab4+C5 2 셨 | Ab4+C5 1 도 ( | Bb4+Db5 1 ) | Bb4+Db5 2 다 | r 2 | Bb4+Db5 2 죄 | Ab4+C5 2 의",
    97: "Gb4+Bb4 2 저 | Gb4+Bb4 2 주 | Gb4+Bb4 2 끊 | Ab4+Db5 2 으 | Ab4+Db5 4 신 | Ab4+Db5 2 주 | Ab4+Db5 2 께",
    98: "C5+Eb5 2 구 | Db5+F5 2 원 | C5+Eb5 2 있 | Bb4+Db5 2 도 | Bb4+Db5 2 다 | r 2 | Bb4+Db5 2 주 | Ab4+C5 2 예",
    99: "Db5 6 수 | Db5 1 나 | Db5 1 의 | Db5 4 산 | C5 3 소 ( | Db5 1 ) || Bb4 6 | Bb4 1 | Bb4 1 | Ab4 4 | Ab4 4",
    100: "Ab4+Db5 8 망 | r 4 | Ab4+Db5 2 그 | Ab4+C5 2 리",
    101: "Db5 2 스 | Db5 2 도 | r 2 | F5 1 나 | F5 1 의 | F5 4 산 | Eb5 3 소 ( | Db5 1 ) || Bb4 2 | Bb4 2 | x 2 | Bb4 1 | Bb4 1 | Ab4 4 | Ab4 4",
    102: "Bb4+Db5 8 망 | r 4 | Bb4+Db5 2 주 | Ab4+C5 2 님",
    103: "Db5 4 은 . | r 2 | F5 1 나 | F5 1 의 | F5 4 산 | Eb5 3 소 ( | Db5 1 ) || Bb4 4 . | x 2 | Bb4 1 | Bb4 1 | Ab4 4 | Ab4 4",
    104: "Ab4+Db5 16 망",
}

# ── 3) 낮은음자리 합창 (T/B) ──
TB = {
    30: "r 8 | r 2 | Db3 2 | F3 2 | Ab3 2",
    31: "Bb3 4 | Bb3 4 ~ | Bb3 2 | Bb3 2 | Bb3 2 | Ab3 2",
    32: "Ab3 3 ( | F3 1 ) | F3 4 | r 2 | Bb3 2 | Bb3 2 | Ab3 2",
    33: "Ab3 4 | F3 4 | Gb3 4 | Ab3 4",
    34: "Ab3 8 | r 2 | Ab3 2 | Ab3 2 | Ab3 1 | Ab3 1",
    35: "Ab3 4 | Ab3 4 ~ | Ab3 2 | Db4 2 | Db4 2 | Db4 2",
    36: "Db4 3 ( | C4 1 ) | C4 4 | r 4 | Ab3 2 | Ab3 2",
    37: "Gb3 2 | Gb3 2 ~ | Gb3 2 | Gb3 1 | Gb3 1 | Ab3 4 | Ab3 4",
    38: "F3 8 | r 4 | F3+Db4 2 | F3+Db4 2",
    39: "Gb3+Db4 8 | Db3+Db4 4 | Db3+Ab3 2 | Db3+Ab3 2",
    40: "Ab3+C4 2 | Ab3+C4 2 | Ab3+C4 2 | Ab3+C4 2 | Bb3+Db4 2 | r 2 | F3+Db4 2 | F3+Db4 2",
    41: "Gb3+Db4 8 | Db3+Db4 4 | Db3+Ab3 2 | Db3+Ab3 2",
    42: "Ab3+C4 2 | Ab3+C4 2 | Ab3+C4 2 | Ab3+C4 2 | Bb3+Db4 2 | r 2 | F3+Db4 2 | F3+Db4 2",
    43: "Gb3+Db4 2 | Gb3+Db4 2 | Gb3+Db4 2 | Gb3+Db4 2 | F3+Db4 4 | F3+Db4 2 | F3+Db4 2",
    44: "Ab3+C4 2 | Ab3+C4 2 | Ab3+C4 2 | Ab3+C4 2 | Bb3+Db4 2 | r 2 | F3+Db4 2 | F3+Db4 2",
    45: "Gb3+Bb3 6 | Gb3+Bb3 1 | Gb3+Bb3 1 | Ab3+Db4 4 | Ab3+C4 4",
    46: "Ab3+Db4 8 | r 4 | Db4+F4 2 | C4+Eb4 2",
    47: "Db4 8 | Db4 4 | Db4 2 | F4 2 || Bb3 4 ~ ( | Bb3 3 | Ab3 1 ) | Ab3 4 | Ab3 2 | Db4 2",
    48: "C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 1 ( | Db4+F4 1 ) | Db4+F4 2 | r 2 | Db4+F4 2 | C4+Eb4 2",
    49: "Db4 8 | Db4 4 | Db4 2 | F4 2 || Bb3 4 ~ ( | Bb3 3 | Ab3 1 ) | Ab3 4 | Ab3 2 | Db4 2",
    50: "C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 1 ( | Db4+F4 1 ) | Db4+F4 2 | r 2 | Db4+F4 2 | C4+Eb4 2",
    51: "Bb3+Db4 2 | Bb3+Db4 2 | Bb3+Db4 2 | Db4+Gb4 2 | Db4+F4 4 | Db4+F4 2 | Db4+F4 2",
    52: "Eb4+Ab4 2 | F4+Ab4 2 | Eb4+Ab4 2 | Db4+Eb4 2 | Db4+F4 2 | r 2 | Db4+F4 2 | C4+Eb4 2",
    53: "Db4+Gb4 6 | Db4+Gb4 1 | Db4+Gb4 1 | Db4+Gb4 4 | C4+Eb4 3 ( | Db4+F4 1 )",
    54: "Db4+F4 16",
    55: "r 4 | Bb3+Gb4 4 ( | Ab3+F4 4 | F3+Db4 4 )",
    56: "C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 1 ( | Db4+F4 1 ) | Db4+F4 4 | r 4",
    57: "r 4 | Bb3+Gb4 4 ( | Ab3+F4 4 | F3+Db4 4 )",
    58: "C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 1 ( | Db4+F4 1 ) | Db4+F4 4 | r 4",
    59: "r 4 | Bb3+Gb4 4 ( | Ab3+F4 4 | F3+Db4 4",
    60: "Ab3+C4 8 | Db4+F4 2 ) | r 2 | Db4+F4 2 | C4+Eb4 2",
    61: "Db4+Gb4 6 | Db4+Gb4 1 | Db4+Gb4 1 | Db4+Gb4 4 | C4+Eb4 3 ( | Db4+F4 1 )",
    62: "Db4+F4 16",
    63: "r 8 | r 2 | Db3 2 언 | Db3 2 약 | F3 2 된",
    64: "F3 4 아 | F3 4 침 ~ | F3 2 | Db3 2 장 | Eb3 2 사 | F3 2 된",
    65: "F3 3 몸 ( | Eb3 1 ) | Eb3 4 에 | r 2 | Db3 2 부 | F3 2 활 | Ab3 2 의",
    66: "Bb3 4 호 | Bb3 4 흡 ~ | Bb3 2 | Ab3 2 시 | Ab3 3 작 | F3 1 됐",
    67: "Eb3 8 네 | r 2 | Db3 2 유 | Db3 2 다 | F3 2 의",
    68: "F3 4 사 | F3 4 자 ~ | F3 2 | Db3 2 위 | Eb3 2 엄 | F3 2 찬",
    69: "F3 3 선 ( | Eb3 1 ) | Eb3 4 포 | r 4 | F3 2 사 | Eb3 1 망 ( | Db3 1 )",
    70: "Db3 4 이 | Db3 2 무 | F3 2 너 | F3 4 졌 | Eb3 3 도 ( | Db3 1 )",
    71: "Db3 8 다 | r 2 | Db3 2 | Db3 2 | F3 2",
    72: "F3 4 | F3 4 ~ | F3 2 | Db3 2 | Eb3 2 | F3 2",
    73: "F3 3 ( | Eb3 1 ) | Eb3 4 | r 2 | Db3 2 | Db4 2 | C4 2",
    74: "Bb3 4 | Bb3 4 ~ | Bb3 2 | Db4 2 | Db4 3 | Eb4 1",
    75: "Eb4 8 | r 2 | Db4 2 | Db4 2 | F4 2",
    76: "F4 4 > | F4 4 > ~ | F4 2 | Db4 2 | Eb4 2 | F4 2",
    77: "F4 3 ( | Eb4 1 ) | Eb4 4 | r 4 | F4 2 | Eb4 1 ( | Db4 1 )",
    78: "Db4 4 | Db4 2 | F4 2 | F4 4 | Eb4 3 ( | Db4 1 )",
    79: "Db4 8 | r 4 | F4 2 | Eb4 1 ( | Db4 1 )",
    80: "Db4 4 | Db4 2 | F4 2 | F4 4 | Eb4 3 ( | Db4 1 )",
    81: "Db4 8 | r 4 | F4 2 | Eb4 1 ( | Db4 1 )",
    82: "Db4 4 . | Db4 2 | F4 2 | F4 4 | Eb4 3 ( | Db4 1 )",
    83: "Db4 16 ~",
    84: "Db4 12 | r 4",
    85: "r 4 | Bb3+Gb4 4 워 ( | Ab3+F4 4 | F3+Db4 4 )",
    86: "C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 1 ( | Db4+F4 1 ) | Db4+F4 8 || x 8 | Db4 2 찬 | C4 2 양 | Bb3 2 하 | Ab3 2 여",
    87: "r 4 | Gb4 4 ( | F4 4 | Db4 4 ) || Bb3 8 라 ( | Ab3 4 ) | Ab3 2 | Ab3 2",
    88: "C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 1 ( | Db4+F4 1 ) | Db4+F4 8",
    89: "r 4 | Bb3+Gb4 4 워 ( | Ab3+F4 4 | F3+Db4 4 )",
    90: "Eb4+Ab4 2 | F4+Ab4 2 | Eb4+Ab4 2 | Db4+Eb4 2 | Db4+F4 2 | r 2 | Db4+F4 2 | C4+Eb4 2",
    91: "Db4+Gb4 4 ~ | Db4+Gb4 2 | Db4+Gb4 1 | Db4+Gb4 1 | Db4+Gb4 4 | C4+Eb4 3 ( | Db4+F4 1 )",
    92: "Ab3+Db4 12 | r 4",
    93: "r 4 | Bb3+Gb4 4 워 ( | Ab3+F4 4 | F3+Db4 4 )",
    94: "C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 2 | C4+Eb4 1 ( | Db4+F4 1 ) | Db4+F4 8 || x 8 | Ab3 2 찬 | Bb3 2 양 | C4 2 하 | C4 2 여",
    95: "r 4 | Gb4 4 ( | F4 4 | Db4 4 ) || Bb3 8 라 ( | Ab3 4 ) | Ab3 2 자 | Ab3 2 유",
    96: "C4+Eb4 2 케 | C4+Eb4 2 하 | C4+Eb4 2 셨 | C4+Eb4 1 도 ( | Db4+F4 1 ) | Db4+F4 8 다",
    97: "r 4 | Bb3+Gb4 4 워 ( | Ab3+F4 4 | F3+Db4 4 )",
    98: "Eb4+Ab4 2 | F4+Ab4 2 | Eb4+Ab4 2 | Db4+Eb4 2 | r 4 | Db4+F4 2 | C4+Eb4 2 || x 8 | Db4 2 구 | C4 2 원 | Bb3 2 있 | Ab3 2 도",
    99: "Bb3+Gb4 6 다 | Db4+Gb4 1 | Db4+Gb4 1 | Db4+Gb4 4 | C4+Eb4 3 ( | Db4+F4 1 )",
    100: "Db4+F4 8 | r 4 | Db4+F4 2 | C4+Eb4 2",
    101: "Db4+Gb4 2 | Db4+Gb4 2 | r 2 | Db4+Gb4 1 | Db4+Gb4 1 | Db4+Gb4 4 | C4+Eb4 3 ( | Db4+F4 1 )",
    102: "Db4+F4 8 | r 4 | Db4+F4 2 | C4+Eb4 2",
    103: "Db4+Gb4 4 . | r 2 | Db4+Gb4 1 | Db4+Gb4 1 | Db4+Eb4 4 | C4+Eb4 3 ( | Db4+F4 1 )",
    104: "Db4+F4 16",
}

# ── 4·5) 피아노: 오른손 / 왼손 ──
RH2 = "F4 2 | Gb4 2 | Ab4 2 | F4 2 | Db5 4 | C5 4"
LH2 = "Db2+Db3 16"
RH = {
    1: "Ab4 16",
    2: RH2,
    3: "F4 2 | Gb4 2 | Ab4 4 ~ | Ab4 8",
    4: RH2,
    5: "F4 2 | Gb4 2 | Db5 4 ~ | Db5 8",
    7: "Ab3+Eb4 4 | C4 8 | r 4",
    8: "Db4 4 ~ | Db4 2 | Ab3 1 | Bb3 1 | Db4 8",
    9: "r 4 | C4 4 | Eb4 8",
    10: "r 6 | Db4 2 ~ | Db4+Eb4 8",
    12: "Db4 4 ~ | C4+Db4 4 | Db4 4 | C4 4",
    13: "Db4 4 | Db4 12",
    15: "Db4 4 | r 8 | Bb3 4 || Ab3 12 | x 4",
    16: "Bb3 8 | Bb3 8",
    17: "r 4 | Ab3 2 | Db4 2 | C4+Eb4 8",
    18: "Ab3+Db4+F4 8 | r 4 | Ab3 4",
    20: "Bb3 8 | Ab3 6 | C4 2",
    21: "F4 2 | Gb4 2 | Ab4 2 | F4 2 | Db5 4 | C5 4",
    22: "F4 2 | Gb4 2 | Db5 4 ~ | Db5 4 ~ | Db5 3 | Ab4 1",
    24: "Ab4+C5 4 | Ab4+C5 3 | Ab4+C5 1 | Ab4+C5 4 | Ab4+C5 3 | Ab4+C5 1",
    25: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | F4+Bb4+Db5 4 | F4+Bb4+Db5 3 | F4 1",
    26: "Ab4 4 | Gb4+Ab4 3 | Ab4 1 | Ab4+C5 4 | Ab4+C5 2 | Ab4 1 | C5 1",
    28: "Ab4 4 | Ab4+Db5 3 | Ab4 1 | Ab4+Eb5 3 | Ab4 1 | Ab4+Eb5 2 | Ab4 1 | Eb5 1",
    29: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 2 | Gb4 1 | Db5 1 | Ab4+Db5 3 | Ab4 1 | Ab4+C5 3 | Ab4+C5 1 ~",
    30: "F4+Ab4+Db5 4 | F4+Ab4+Db5 2 | F4 1 | F4+Ab4+Db5 1 | F4+Ab4+Db5 4 | F4+Ab4+Db5 2 | F4 1 | Ab4 1",
    31: "Gb4+Bb4+Db5 3 | Gb4 1 | Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1",
    33: "F4+Bb4+Db5 4 | F4+Bb4+Db5 3 | F4 1 | F4+Bb4+Db5 4 | F4 3 | F4+Db5 1",
    34: "Ab4+C5 4 | Eb4+Ab4+C5 3 | Eb4 1 | Eb4+Ab4+C5 4 | Eb4+Ab4+C5 3 | Eb4 1",
    35: "F4+Ab4+Db5 4 | F4+Ab4+Db5 3 | F4 1 | F4+Ab4+Db5 4 | F4+Ab4+Db5 3 | F4 1",
    37: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | Ab4+C5 4 | Ab4+C5+Eb5 4 ~",
    38: "Db4+F4+Ab4 4 | F4+Ab4+Db5 2 | Db4 1 | F4 1 | r 4 | F4+Ab4+Db5 2 | F4+Ab4+Db5 2",
    39: "Gb4+Bb4+Db5 2 | Gb4+Bb4 1 | Gb4 1 | Gb4+Bb4+Db5 3 | Gb4 1 | Db4+F4+Ab4 3 | Db4 1 ~ | Db4+F4+Ab4 3 | F4 1",
    41: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | Db4+F4+Ab4 4 | Db4+F4+Ab4 3 | F4 1",
    42: "Ab4+C5 4 | Eb4+Ab4+C5 2 | Eb4 1 | Eb4+Ab4+C5 1 | F4+Bb4+Db5 4 | F4+Bb4+Db5 4",
    43: "Gb4+Bb4+Db5 2 | Gb4 2 | Gb4+Bb4+Db5 3 | Gb4 1 | Db4+F4+Ab4 3 | Db4 1 ~ | Db4+F4+Ab4 2 | Db4+F4 1 | Ab4+Db5 1",
    44: "Eb4+Ab4+C5 4 | Eb4+Ab4+C5 2 | Eb4 1 | Eb4+Ab4+C5 1 | F4+Bb4+Db5 3 | F4 1 | F4+Bb4+Db5 4",
    45: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | Ab4 4 | Ab4+C5 3 | Ab4 1",
    46: "Db4+F4+Ab4 4 | x 12",
    47: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | Db4+F4+Ab4 3 | Db4 1 ~ | Db4+F4+Ab4 3 | F4 1",
    48: "Eb4+Ab4+C5 4 | Eb4+Ab4+C5 2 | Eb4 1 | Ab4+C5 1 | F4+Bb4+Db5 4 | F4+Bb4+Db5 3 | F4 1",
    49: "x 12 | F4+Ab4+Db5 2 | Db4 1 | F4 1",
    50: "Eb4+Ab4+C5 4 | Eb4+Ab4+C5 2 | Eb4 1 | Ab4+C5 1 | F4+Bb4+Db5 4 | F4+Bb4+Db5 4",
    51: "Gb4+Bb4+Db5 2 | Gb4+Bb4 2 | Gb4+Bb4+Db5 3 | Gb4+Bb4 1 | Db4+F4+Ab4 2 | F4+Ab4+Db5 2 | Db4+F4+Ab4 3 | F4 1",
    52: "F4+Ab4+C5 4 | F4+Ab4+C5 2 | F4+Ab4+C5 2 | F4+Bb4+Db5 4 | x 4",
    53: "x 4 | Gb4+Bb4+Db5 3 | Gb4+Bb4+Db5 1 | Ab4+Db5 4 | C5+Eb5 4",
    54: "Db4+F4+Ab4 4 | F4+Ab4+Db5 4 ( | Ab4 4 ) | F4+Ab4+Db5 2 | F4+Ab4+Db5 2 || Db4 8 | Db4 6 | x 2",
    55: "x 8 | Db4+F4+Ab4 3 | Db4 1 ~ | Db4+F4+Ab4 4",
    56: "Eb4+Ab4+C5 4 | Eb4+Ab4+C5 3 | Eb4 1 | F4+Bb4+Db5 4 | F4+Bb4+Db5 3 | F4 1",
    57: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | Db4+F4+Ab4 3 | Db4 1 ~ | Db4+F4+Ab4 4",
    58: "Eb4+Ab4+C5 4 | Eb4+Ab4+C5 3 | Eb4+Ab4+C5 1 | x 8",
    59: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4+Bb4+Db5 1 | Db4+F4+Ab4 3 | Db4 1 ~ | Db4+F4+Ab4 4",
    60: "Eb4+Ab4+C5 4 | Eb4+Ab4+C5 4 | F4+Bb4+Db5 4 | F4+Bb4+Db5 4",
    61: "Gb4+Bb4+Db5 4 | x 12",
    62: "Db5 4 | Ab4 4 | Gb4 4 | F4 4",
    63: "Db5 4 | Ab4 4 | Gb4 4 | F4 4",
    64: "F4+Ab4+Db5 8 ~ | F4+Ab4+Db5 6 | F4 2",
    66: "Gb4+Bb4+Db5 8 | Bb4 4 | Db5 4",
    67: "Ab4 8 ~ | Ab4+C5 4 ~ | Ab4+C5 3 | Ab4 1 ~",
    68: "Ab4 16",
    69: "C5+F5 4 | C5+Eb5 12",
    70: "Bb4+Db5 12 | C5+Eb5 4 || x 8 | Ab4 8 ~",
    71: "Ab4+Db5 4 | F4+Ab4+Db5 2 | Db4 2 ~ | Db4+F4+Ab4 3 | F4 1 | Ab4+C5 4 ~",
    72: "F4+Ab4+Db5 3 | Db4 1 ~ | Db4+F4+Ab4 3 | F4 1 | Db4 1 | F4 1 | Ab4 1 | F4+Ab4+Db5 1 | Db4+Ab4+Db5 1 | F4 2 | F4+Ab4+Db5 1",
    73: "Ab4+Db5 4 | Ab4+C5+Eb5 3 | Ab4 1 | x 8",
    74: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4+Bb4 1 | F4+Bb4+Db5 4 | F4+Bb4+Db5 4",
    75: "Ab4+Eb5 4 | Ab4+Eb5 3 | Ab4 1 | Ab4+C5+Eb5 4 | Ab4+C5+Eb5 2 | Ab4+C5+Eb5 2",
    76: "F4+Ab4+Db5 4 | F4+Ab4+Db5 4 | F4+Ab4 4 | F4+Ab4 4",
    77: "F4+Ab4+C5 3 | Ab4 1 | x 12",
    78: "Gb4+Bb4+Db5 3 | Gb4 1 | Gb4+Bb4+Db5 4 | Ab4 3 | Ab4 1 | Ab4+Db5 4",
    79: "F4+Ab4+Db5 3 | F4 1 | F4+Ab4+Db5 3 | F4 1 | F4+Ab4+Db5 3 | Db4 1 | Db4+F4+Ab4 2 | Db4 1 | F4 1",
    80: "Gb4+Bb4+Db5 4 | x 12",
    81: "F4+Bb4+Db5 4 | F4+Bb4+Db5 4 | F4+Db5 4 | F4+Db5 4",
    82: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 4 | Ab4+Db5+F5 4 | Ab4+C5+Eb5 4",
    83: "F4+Db5 16",
    84: "r 1 | F4+Db5 1 | F4+Db5 1 | F4+Db5 1 | F4+Db5 1 | F4+Db5 1 | F4+Db5 1 | F4+Db5 1 | F4+Db5 2 | r 2 | Ab4+Db5+F5+Ab5 4",
    85: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 4 | F4+Ab4+Db5 4 | F4+Ab4+Db5 4",
    86: "Ab4+C5 4 | Ab4+C5+Eb5 4 | F4+Bb4+Db5 4 | F4+Bb4+Db5 4",
    87: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 4 | F4+Ab4+Db5 4 | F4+Ab4+Db5 4",
    88: "F4+Ab4+C5 4 | F4+Ab4+C5 4 | F4+Bb4+Db5 4 | F4+Bb4+Db5 4",
    89: "Gb4+Bb4 4 | Gb4+Bb4 4 | F4+Ab4+Db5 4 | F4+Ab4+Db5 4",
    90: "Ab4+C5+Eb5 4 | Ab4+C5+Eb5 4 | F4+Bb4+Db5 4 | F4+Bb4+Db5 2 | F4+Ab4+Db5 2",
    91: "Gb4+Bb4+C5 4 | Gb4+Bb4+C5 3 | Gb4 1 | Ab4+Db5+Eb5 4 | Ab4+C5+Eb5 4",
    92: "F4+Ab4+Db5 3 | Db4 1 | F4+Ab4+Db5 2 | Db4 1 | F4 1 | x 8",
    93: "Gb4+Bb4+C5 3 | Gb4 1 | Gb4+Bb4+C5 3 | Gb4+Bb4 1 | F4+Ab4+Db5 3 | F4 1 | F4+Ab4+Db5 3 | F4+Db5 1",
    94: "Eb4+Ab4+C5 3 | Eb4 1 | Eb4+Ab4+C5 3 | Eb4 1 | F4+Bb4+C5 3 | F4 1 | F4+Bb4+C5 3 | F4 1",
    95: "Gb4+Bb4+Db5 3 | Gb4 1 | Gb4+Bb4+Db5 3 | Gb4+Bb4+Db5 1 | F4+Ab4+Db5 4 | F4+Ab4+Db5 3 | F4+Db5 1",
    96: "Eb4+Ab4+C5 4 | Eb4+Ab4+C5 3 | F4+Ab4+C5 1 | F4+Bb4+C5 4 | F4+Bb4+Db5 3 | F4+Bb4 1",
    97: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | F4+Ab4+Db5 4 | F4+Ab4+Db5 3 | F4+Db5 1",
    98: "Eb4+Ab4+C5 3 | Eb4+Ab4+C5 1 | Eb4+Ab4+C5 2 | Eb4+C5 2 | F4+Bb4+Db5 2 | F4+Bb4+Db5 2 | F4+Bb4+Db5 2 | F4+Ab4 2",
    99: "Gb4+Bb4+Db5 2 | Bb4+Db5 2 | Gb4+Bb4+Db5 2 | Gb4+Bb4+Db5 2 | Ab4 4 | Ab4+C5+Eb5 3 | Ab4 1",
    100: "F4+Bb4+Db5 2 | F4+Bb4+Db5 2 | F4+Bb4+Db5 2 | F4+Bb4+Db5 2 | Bb4+Db5 4 | F4+Bb4+Db5 2 | F4+Bb4+Db5 2",
    101: "Gb4+Bb4+Db5 4 | Gb4+Bb4+Db5 3 | Gb4 1 | Ab4+Eb5 4 | x 4",
    102: "x 8 | F4+Ab4+Db5 4 | F4+Ab4+Db5 3 | Ab4 1",
    103: "Gb4+Bb4+Db5 6 | F4+Ab4+Db5+Ab5 1 | F4+Ab4+Db5+Ab5 1 | Ab4+Db5+F5+Ab5 4 | Ab4+C5+Eb5+Ab5 4",
    104: "Ab4+Db5+F5+Ab5 16",
    105: "Db5+Db6 4 | r 4 | r 8",
}
LH = {
    2: LH2,
    3: "F2+F3 2 | Gb3 2 | Ab3 4 ~ | Ab3 8",
    4: LH2,
    5: "Gb3 2 | Db3 2 | Gb3 2 | Db4 2 ~ | Db4 8 || Gb2 16",
    6: "Db3+Ab3 12 | F3 2 | Db3 2",
    7: "Ab2 12 | Eb3 4",
    8: "r 4 | Gb3 4 | Bb2 8 || Gb2+Db3 8 | x 8",
    9: "Ab2 2 | Eb3 4 | Ab3 2 ~ | Ab3 8",
    11: "Ab2+Eb3 16",
    12: "Gb2 2 | Db3 6 | Ab2 2 | Eb3 6",
    13: "Db3 2 | Ab3 6 ~ | Ab3 4 | Ab3 4",
    14: "Gb2+Gb3 6 | Db3 2 ~ | Db3 8",
    16: "Bb2+F3 6 | F3 2 | r 8",
    17: "Ab3 8 | r 8 || Ab2 16",
    19: "Ab2 16",
    20: "Gb2+Gb3 2 | Db3 2 ~ | Db3+Gb3 4 | Ab2+Gb3 8",
    21: "Db3+Db4 2 | F3 2 | F3+Ab3 2 | Db4 2 ~ | Db4 8",
    22: "Gb2 2 | Db3 2 | Db3+Gb3 2 | Bb3 2 ~ | Bb3 3 | Ab2 1 | Gb3+Bb3+C4 4 || x 12 | Ab2 1 | Ab1+Ab2 1 | Ab1+Ab2 1 | Ab1+Ab2 1",
    23: "Db2 8 | Db2 8",
    25: "Gb2 6 | Gb2 2 | Bb2 6 | Bb2 2",
    26: "Ab2 6 | Ab2 2 ~ | Ab1+Ab2 4 | Ab2 2 | Ab1 1 | Ab2 1",
    27: "Db2 8 | Db2 8",
    29: "Gb2 8t | Gb2 4t ] | Ab2 4 | Ab1 2 | Ab2 2",
    30: "Db2 8t | Db3 4t ] | Db2 4t | Db3 4t | Db2 4t",
    32: "Db2 8 | Db2+Db3 6 | Db3 2",
    33: "Bb2 6 | Bb2 2 | Bb2 6 | Bb2 2",
    34: "Ab2 6 | Ab2 2 ~ | Ab1+Ab2 6 | Ab2 2",
    36: "Ab2 6 | Ab2 2 | Ab2 6 | Ab2 2",
    37: "Gb2 6 | Gb2 2 | Ab2 4 ~ | Ab1+Ab2 4",
    38: "Db2 8 | Db2 1 | Db2 1 | Db2 1 | Db2 1 | Db2 1 | Db2 1 | Db2 1 | Db2 1",
    40: "Ab2 6 | Ab2 2 | Bb2 3 | Bb2 1 | r 2 | Bb2 2",
    41: "Gb2 3 | Gb2 1 | r 2 | Gb2 2 | Db2 6 | Db2 2",
    42: "Ab2 4 | r 1 | Ab2 2 | Ab2 1 | Bb2 3 | Bb2 1 | r 2 | Bb2 2",
    44: "Ab2 4 | r 1 | Ab2 2 | Ab2 1 | Bb2 6 | Bb2 2",
    45: "Gb2 6 | Gb2 2 | Ab2 3 | Ab2 1 | Ab1 2 | Ab2 2",
    46: "Db2 8 | Db2 3 | Db2 1 | Db2 2 | Db2 1 | Db2 1",
    47: "Gb2 3 | Gb2 1 ~ | Gb2 2 | Gb2 2 | Db2 6 | Db2 2",
    48: "Ab2 3 | Ab2 1 | r 1 | Ab2 1 | Ab2 1 | Ab2 1 | Bb2 3 | Bb2 1 ~ | Bb2 2 | Bb2 2",
    50: "Ab2 3 | Ab2 1 | r 1 | Ab2 2 | Ab2 1 | Bb2 3 | Bb2 1 ~ | Bb2 2 | Bb2 2",
    51: "Gb2 6 | Gb2 2 | Db2 6 | Db2 2",
    53: "Gb2 3 | Gb2 1 | r 2 | Gb2 2 | Ab2 4 ~ | Ab1+Ab2 4",
    54: "Db2 6 | Db2 2 | r 1 | Db2 1 | Db2 1 | Db2 1 | Db2 3 | Db2 1",
    55: "Gb2 6 | Gb2 2 | Db2 6 | Db2 2",
    56: "x 8 | Bb2 3 | Bb2 1 ~ | Bb2 2 | Bb2 2",
    57: "Gb2 6 | Gb2 2 | Db2 6 | Db2 2",
    58: "x 8 | Bb2 6 | Bb2 2",
    59: "Gb2 6 | Gb2 2 | Db2 6 | Db2 2",
    60: "Ab2 6 | Ab2 2 | Bb2 6 | Ab2 2",
    61: "x 8 | Ab2 4 ~ | Ab1+Ab2 4",
    62: "Db4 8 | x 8 || F3+Ab3 4 | Ab3 4 | Gb3 4 | F3 4",
    63: "Db4 4 | Ab3 4 | Gb3 4 | F3 4",
    65: "Ab2 16",
    66: "Gb2 8 | F2 8",
    67: "Ab2 16",
    68: "Db2+Db3 16",
    70: "Gb2+Gb3 4 ~ | Gb2+Gb3 3 | Gb3 1 | Ab2 8",
    71: "Db2+Db3+F3 8 ~ | Db2 2 | Db2 2 | Ab1+Ab2 2 | Ab1 1 | Ab1+Ab2 1",
    73: "Ab2 3 | Ab2 1 | r 2 | Ab2 2 | Ab1+Ab2 4 ~ | Ab1+Ab2 2 | Ab1 2",
    74: "Gb2 3 | Gb2 1 | r 2 | Gb2 2 | Bb1+Bb2 3 | Bb2 1 ~ | Bb2 2 | Bb1 2",
    75: "Ab2 3 | Ab2 1 | r 2 | Ab2 2 | Ab2 8 || x 8 | r 1 | Ab1 1 | Ab1 1 | Ab1 1 | Ab1 1 | Ab1 1 | Ab1 1 | Ab1+Ab2 1",
    76: "x 12 | Db2 2 | Db2 2",
    77: "F2 2 | F2 1 | F2 1 | F2 2 | F2 1 | F2 1 ~ | F2 1 | F2 1 | F2 2 | F2 2 | F2 2",
    78: "Gb2 2 | Gb2 1 | Gb2 1 | Gb2 2 | Gb2 2 | Ab2 2 | Ab2 2 | Ab1 2 | Ab2 2",
    79: "Db2+Db3 3 | Db2 1 ~ | Db2 2 | Db2 2 ~ | Db2+Db3 2 | Db2 2 | Db3 1 | Db2 3",
    80: "Gb2 3 | Gb2 1 | r 2 | x 2 | x 8",
    81: "Bb1+Bb2 3 | Bb2 1 ~ | Bb2 2 | Bb1 2 | Bb1+Bb2 4 | Bb1+Bb2 2 | Ab1+Ab2 2",
    82: "Gb2 4 | Gb2 4 | Ab2 4 | Ab1+Ab2 4",
    83: "Db3 16 || Db2 2 | Db2 1 | Db2 1 | Db2 1 | Db2 1 | Db2 1 | Db2 1 | x 8",
    84: "x 4 | Db2+Db3 1 | Db2+Db3 1 | Db2+Db3 1 | Db2+Db3 1 | Db2+Db3 2 | r 2 | Db2+Db3 4",
    85: "Gb2 3 | Gb2 1 | r 2 | Gb2 2 | Db2+Db3 3 | Db2+Db3 1 ~ | Db2+Db3 2 | Db2 2",
    86: "Ab2 3 | Ab2 1 | r 2 | x 2 | x 8",
    87: "Gb2 4 | r 2 | Gb2 2 | Db2+Db3 3 | Db2+Db3 1 ~ | Db3 2 | Db2 2",
    88: "Ab2 3 | Ab2 1 | r 2 | Ab2 2 | Bb1+Bb2 3 | Bb1+Bb2 1 ~ | Bb2 2 | Bb1 2",
    89: "Gb2+Db3 2 | Gb2 2 | Db3 2 | Gb2 2 | Db2+Db3 3 | Db2+Db3 1 ~ | Db2+Db3 2 | Db2 2",
    90: "Ab2 4 | Ab1 2 | Ab2 2 | Bb1 2 | Bb2 4 | Ab1+Ab2 2",
    91: "Gb2 3 | Gb1 1 ~ | Gb1 2 | Gb2 2 | Ab1+Ab2 3 | Ab2 1 ~ | Ab2 2 | Ab1 2",
    92: "Db2 8 | x 8",
    93: "Gb2 2 | Gb2 1 | Gb2 1 | Gb2 2 | Gb2 2 | Db2 2 | Db2 1 | Db2 1 | Db2 2 | Db2 2",
    94: "Ab2 2 | Ab2 4 | Ab2 2 | Bb1+Bb2 2 | Bb2 2 | Bb1 2 | Bb2 2",
    96: "Ab2 12 | Bb2 2 | Bb1 2 || Ab1 4 | Ab1 2 | Ab1 2 | Ab1 4 | Bb1 2 | Bb1 2",
    97: "Gb2 12 | x 4 || Gb1 2 | Gb1 1 | Gb1 1 | Gb1 2 | Gb1 1 | Gb1 1 | Db2 2 | Db2 1 | Db2 1 | Db2 2 | Db2 2",
    99: "Gb2 12 | Ab2 2 | Ab2 2 || Gb1 2 | Gb1 2 | Gb1 1 | Gb1 1 | Gb1 2 | Ab1 2 | Ab1 1 | Ab1 1 | Ab1 2 | Ab1 2",
    100: "Bb2 8 | x 8 || Bb1 3 | Bb1 1 | Bb1 3 | Bb1 1 | Ab1+Ab2 2 | Ab2 1 | Ab1 1 | Ab1 3 | Ab1 1",
    102: "Bb1 2 | Bb2 1 | Bb1 1 | Bb1 3 | Bb1 1 | Ab1+Ab2 2 | Ab2 1 | Ab1 1 | Ab1 2 | Ab2 2",
    103: "Gb2 3 | Gb2 1 | Gb3 2 | Gb2 2 | Ab2+Ab3 4 | Ab2+Ab3 4",
    104: "Db2 8 trem | Db3 8 trem",
    105: "Db2+Db3 4 | r 4 | r 8",
}

# ── 글자·빠르기·셈여림 (보표, 마디) → [(위치, 종류, 값)] ──
WORDS = {
    ("P1", 1): [("above", "tempo", ("With assurance, steadily ", 72))],
    ("P1", 22): [("above", "tempo", ("A little faster ", 76))],
    ("P2", 13): [("below", "words", "S/A unis.")],
    ("P3", 30): [("below", "words", "T/B unis.")],
    ("P2", 47): [("above", "words", "div.")],
    ("P3", 63): [("below", "words", "T/B unis.")],
    ("P2", 83): [("above", "cresc", "start")],
    ("P2", 84): [("above", "cresc", "stop")],
    ("P2", 92): [("above", "dyn", "f")],
    ("P4", 83): [("above", "cresc", "start")],
    ("P4", 84): [("above", "cresc", "stop")],
    ("P4", 92): [("above", "dyn", "f")],
}


def pitch_xml(p):
    step, acc, octv = p[0], p[1:-1], p[-1]
    alter = {"#": 1, "b": -1, "n": 0}[acc] if acc else ALT.get(step, 0)
    return (f"<pitch><step>{step}</step>" + (f"<alter>{alter}</alter>" if alter else "")
            + f"<octave>{octv}</octave></pitch>")


class Voice:
    """한 성부의 상태(붙임줄·셋잇단·이음줄 멜리스마)를 마디를 넘어 유지한다."""

    def __init__(self, voice, staff=1):
        self.voice, self.staff = voice, staff
        self.ties, self.tup, self.slur, self.trem = set(), 0, False, 0

    def measure(self, line):
        x, pos = "", 0
        for tok in line.split(" | "):
            parts = tok.split()
            head, d = parts[0], parts[1]
            flags = {p for p in parts[2:] if p in FLAGS}
            lyric = next((p for p in parts[2:] if p not in FLAGS), None)
            trip = d.endswith("t")
            base = int(d.rstrip("t"))
            dur = base * U * 2 // 3 if trip else base * U
            typ, dots = TYPES[base]
            tail = (f"<voice>{self.voice}</voice><type>{typ}</type>" + "<dot/>" * dots)
            tm = "<time-modification><actual-notes>3</actual-notes><normal-notes>2</normal-notes></time-modification>" if trip else ""
            tup = ""
            if trip:
                self.tup += 1
                tup = ('<tuplet type="start" bracket="no"/>' if self.tup == 1 else "") + ('<tuplet type="stop"/>' if self.tup == 3 or "]" in flags else "")
                if self.tup == 3 or "]" in flags:
                    self.tup = 0
            if head in ("r", "x"):
                vis = ' print-object="no"' if head == "x" else ""
                mr = ' measure="yes"' if base == 16 else ""
                x += (f"<note{vis}><rest{mr}/><duration>{dur}</duration>{tail}{tm}<staff>{self.staff}</staff>"
                      + (f"<notations>{tup}</notations>" if tup else "") + "</note>")
                self.ties.clear()
                pos += dur
                continue
            tied_from = any(p in self.ties for p in head.split("+"))
            if lyric is None and self.slur and not tied_from:
                lyric = "-"
            if "(" in flags:
                self.slur = lyric not in (None, "-")
            sl = ('<slur type="start" number="1"/>' if "(" in flags else "") + ('<slur type="stop" number="1"/>' if ")" in flags else "")
            art = "".join(t for f, t in ((">", "<accent/>"), (".", "<staccato/>")) if f in flags)
            art = f"<articulations>{art}</articulations>" if art else ""
            orn = ""
            if "trem" in flags:
                self.trem += 1
                orn = f'<ornaments><tremolo type="{"start" if self.trem == 1 else "stop"}">3</tremolo></ornaments>'
                self.trem %= 2
            new = set()
            for k, p in enumerate(head.split("+")):
                stop, start = p in self.ties, "~" in flags
                if start:
                    new.add(p)
                t = ('<tie type="stop"/>' if stop else "") + ('<tie type="start"/>' if start else "")
                n = ('<tied type="stop"/>' if stop else "") + ('<tied type="start"/>' if start else "")
                if k == 0:
                    n += tup + sl + art + orn
                x += ("<note>" + ("<chord/>" if k else "") + pitch_xml(p) + f"<duration>{dur}</duration>" + t + tail
                      + ("<accidental>natural</accidental>" if p[1:2] == "n" else "") + tm + f"<staff>{self.staff}</staff>"
                      + (f"<notations>{n}</notations>" if n else "")
                      + (f'<lyric number="1"><syllabic>single</syllabic><text>{escape(lyric)}</text></lyric>' if k == 0 and lyric else "")
                      + "</note>")
            if ")" in flags:
                self.slur = False
            self.ties = new
            pos += dur
        assert pos == BAR, (line, pos / U)
        return x


def direction(place, kind, val, staff=1):
    if kind == "tempo":
        text, bpm = val
        dt = (f'<direction-type><words font-weight="bold">{escape(text)}</words></direction-type>'
              f"<direction-type><metronome><beat-unit>quarter</beat-unit><per-minute>{bpm}</per-minute></metronome></direction-type>")
        snd = f'<sound tempo="{bpm}"/>'
    elif kind == "words":
        dt, snd = f'<direction-type><words font-weight="bold" font-size="9">{escape(val)}</words></direction-type>', ""
    elif kind == "dyn":
        dt, snd = f"<direction-type><dynamics><{val}/></dynamics></direction-type>", ""
    else:  # cresc start/stop
        dt, snd = f'<direction-type><wedge type="{"crescendo" if val == "start" else "stop"}"/></direction-type>', ""
    return f'<direction placement="{place}">{dt}<staff>{staff}</staff>{snd}</direction>'


def attrs(clef, staves=1):
    c = "".join(f'<clef number="{i + 1}"><sign>{s}</sign><line>{ln}</line></clef>' for i, (s, ln) in enumerate(clef))
    return (f"<attributes><divisions>{DIV}</divisions><key><fifths>{FIFTHS}</fifths></key>"
            f"<time><beats>4</beats><beat-type>4</beat-type></time>"
            + (f"<staves>{staves}</staves>" if staves > 1 else "") + c + "</attributes>")


def head(i):
    return f'<measure number="{i}">' + ('<print new-page="yes"/>' if i in PAGES else '<print new-system="yes"/>' if i in BREAKS else "")


def tail(i):
    if i == NBARS:
        return '<barline location="right"><bar-style>light-heavy</bar-style></barline>'
    if i in DOUBLE:
        return '<barline location="right"><bar-style>light-light</bar-style></barline>'
    return ""


def choir_part(pid, data, clef):
    """한 보표(선율 또는 합창). 두 성부("a || b")면 voice 1·2."""
    vs = [Voice(1), Voice(2)]
    out = []
    for i in range(1, NBARS + 1):
        m = head(i) + (attrs([clef]) if i == 1 else "")
        m += "".join(direction(p, k, v) for p, k, v in WORDS.get((pid, i), []))
        lines = data.get(i, E).split(" || ")
        m += vs[0].measure(lines[0])
        if len(lines) > 1:
            m += f"<backup><duration>{BAR}</duration></backup>" + vs[1].measure(lines[1])
        out.append(m + tail(i) + "</measure>")
    return "".join(out)


def piano_part():
    vs = [Voice(1, 1), Voice(2, 1), Voice(5, 2), Voice(6, 2)]
    out = []
    for i in range(1, NBARS + 1):
        m = head(i) + (attrs([("G", 2), ("F", 4)], 2) if i == 1 else "")
        m += "".join(direction(p, k, v) for p, k, v in WORDS.get(("P4", i), []))
        first = True
        for (data, a, b) in ((RH, vs[0], vs[1]), (LH, vs[2], vs[3])):
            lines = data.get(i, E).split(" || ")
            for v, line in zip((a, b), lines):
                m += ("" if first else f"<backup><duration>{BAR}</duration></backup>") + v.measure(line)
                first = False
        out.append(m + tail(i) + "</measure>")
    return "".join(out)


def build(spatium=1.05):
    k = 1.75 / spatium
    t = lambda v: round(v * k)  # noqa: E731
    vm = 15 * 40 / 7
    defaults = (f"<defaults><scaling><millimeters>{spatium * 4:g}</millimeters><tenths>40</tenths></scaling>"
                f"<page-layout><page-height>{t(1697)}</page-height><page-width>{t(1200)}</page-width>"
                f'<page-margins type="both"><left-margin>{t(57)}</left-margin><right-margin>{t(57)}</right-margin>'
                f"<top-margin>{t(vm)}</top-margin><bottom-margin>{t(vm)}</bottom-margin></page-margins>"
                "</page-layout></defaults>")
    credit = (f'<credit page="1"><credit-type>title</credit-type><credit-words default-x="{t(600)}" '
              f'default-y="{t(1610 + 85 - vm)}" justify="center" valign="top" font-size="18">{escape(TITLE)}'
              "</credit-words></credit>")
    pn = '<part-name print-object="no"></part-name><!-- {} -->'
    plist = ("<part-list>"
             f'<score-part id="P1">{pn.format("Melody")}</score-part>'
             '<part-group type="start" number="1"><group-symbol>bracket</group-symbol></part-group>'
             f'<score-part id="P2">{pn.format("Voice 2")}</score-part>'
             f'<score-part id="P3">{pn.format("Voice 3")}</score-part>'
             '<part-group type="stop" number="1"/>'
             f'<score-part id="P4">{pn.format("Piano")}</score-part>'
             "</part-list>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" '
            '"http://www.musicxml.org/dtds/partwise.dtd">\n'
            f'<score-partwise version="3.1"><work><work-title>{escape(TITLE)}</work-title></work>'
            f"{defaults}{credit}{plist}"
            f'<part id="P1">{choir_part("P1", MEL, ("G", 2))}</part>'
            f'<part id="P2">{choir_part("P2", SA, ("G", 2))}</part>'
            f'<part id="P3">{choir_part("P3", TB, ("F", 4))}</part>'
            f'<part id="P4">{piano_part()}</part>'
            "</score-partwise>\n")


def fix_piano_gap(mscx, space=6.5):
    """피아노 오른손-왼손 간격을 줄마다 고정 (성부 단 최소 간격 minStaffSpread가 피아노에도 적용되는 것 방지)."""
    import re
    s = mscx.decode()
    if "<vspacerFixed>" in s:
        return mscx
    a = s.index('<Staff id="4">', s.index("</Part>", s.rindex("<Part")))  # 피아노 오른손 (P4 첫 단)
    b = s.index("</Staff>", a)
    starts = {1} | BREAKS | PAGES
    n = 0

    def rep(m):
        nonlocal n
        n += 1
        return m.group(0) + (f"\n        <vspacerFixed>{space:g}</vspacerFixed>" if n in starts else "")
    return (s[:a] + re.sub(r"<Measure>", rep, s[a:b]) + s[b:]).encode()


def title_box(mscz, height=4):
    """제목 VBox 자동 크기를 끄고 높이를 줄인다 (MusicXML로는 지정 불가 → .mscz 직접 수정)."""
    import re
    import shutil
    import zipfile
    tmp = str(mscz) + ".tmp"
    with zipfile.ZipFile(mscz) as zi, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            d = zi.read(it.filename)
            if it.filename.endswith(".mscx"):
                d = fix_piano_gap(d)
                d = re.sub(rb"<VBox>\s*<height>[\d.]+</height>(<topGap>.*?<boxAutoSize>0</boxAutoSize>)?",
                           b"<VBox><height>%d</height><topGap>0</topGap><bottomGap>0</bottomGap>"
                           b"<boxAutoSize>0</boxAutoSize>" % height, d, count=1)
            zo.writestr(it, d)
    shutil.move(tmp, mscz)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--title-box"]:
        title_box(sys.argv[2])
        sys.exit()
    out = Path(__file__).with_name("주예수나의산소망.musicxml")
    out.write_text(build())
    print(out)
