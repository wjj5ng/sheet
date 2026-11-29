"""예수님은 누구신가 (새찬송가 96, F.S.Miller 작사 / J.J.Rousseau 작곡) — 20261129.pdf 1~2쪽 직접 전사.
원본은 콘티용으로 절·후렴을 반복해 그렸음 → 절(1~12마디, 4절 가사) + 후렴(13~23마디, 1·2번 괄호) 하나로 정리.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402


def v(*lines):
    return "/".join(lines)


# 절 (가사 "1절/2절/3절/4절")
A1 = "E4 4 {} | E4 2 {} ( | D4 2 ) | C4 4 {} | C4 4 {}"
A2 = "D4 4 {} | D4 4 {} | E4 2 {} ( | D4 2 ) | C4 4 {}"
A3 = "G4 4 {} | G4 2 {} ( | F4 2 ) | E4 4 {} | E4 4 {}"
A4 = "D4 2 {} ( | C4 2 ) | D4 2 {} ( | E4 2 ) | C4 8 {}"
B1 = "E4 4 {} | E4 2 {} ( | F4 2 ) | G4 4 {} | G4 4 {}"
B2 = "A4 4 {} | A4 4 {} | G4 2 {} ( | F4 2 ) | E4 4 {}"
B3 = B1
B4 = "A4 4 {} | A4 4 {} | G4 8 {}"


def syl(*verses):
    """각 절의 음절 문자열(공백 구분)을 음표 순서대로 "1/2/3/4"로 묶음"""
    return [v(*s) for s in zip(*(x.split() for x in verses))]


M1 = A1.format(*syl("1.예 수 님 은", "2.예 수 님 은", "3.예 수 님 은", "4.예 수 님 은"))
M2 = A2.format(*syl("누 구 신 가", "누 구 신 가", "누 구 신 가", "누 구 신 가"))
M3 = A3.format(*syl("우 는 자 의", "약 한 자 의", "추 한 자 의", "온 교 회 의"))
M4 = A4.format(*syl("위 로 와", "강 함 과", "정 함 과", "머 리 와"))
M5 = B1.format(*syl("없 는 자 의", "눈 먼 자 의", "죽 을 자 의", "온 세 상 의"))
M6 = B2.format(*syl("풍 성 이 며", "빛 이 시 며", "생 명 이 며", "구 주 시 며"))
M7 = B3.format(*syl("천 한 자 의", "병 든 자 의", "죄 인 들 의", "모 든 왕 의"))
M8 = B4.format(*syl("높 음 과", "고 침 과", "중 보 와", "왕 이 요"))
M9 = A1.format(*syl("잡 힌 자 의", "죽 은 자 의", "멸 망 자 의", "심 판 하 실"))
M10 = A2.format(*syl("놓 임 되 고", "부 활 되 고", "구 원 되 고", "주 님 되 고"))
M11 = A3.format(*syl("우 리 기 쁨", "우 리 생 명", "우 리 평 화", "우 리 영 광"))
M12 = A4.format(*syl("되 시 네", "되 시 네", "되 시 네", "되 시 네"))
# 후렴 (가사 "처음/반복")
M13 = "r 8 | E4 4 예/(공 | G4 4 수/의)"
M14 = "A4 4 로/를 | r 4 | A4 4 살/행 | G4 4 겠/하"
M15 = "E4 4 네/며 | r 4 | E4 4 그/사 | G4 4 의/랑"
M16 = "A4 4 뜻/을 | r 4 | A4 4 이/전 | B4 4 루/하"
M17 = "C5 4 리/리 | r 4 | C5 4 예/겸 | B4 4 수/손"
M18 = "A4 4 가/히 | r 4 | A4 4 계/주 | G4 4 신/님"
M19 = "E4 4 곳/과 | r 4 | F4 4 가/행 | E4 4 리/하"
M20 = "D4 16 라/"
M21 = "r 8 | E4 4 공 | G4 4 의"
M22 = "D4 16 /리"
M23 = "r 16"

MEASURES = [
    (M1, [(0, "C")], {"repeat_start": True}), (M2, [(0, "G"), (8, "C")]), (M3, []), (M4, [(0, "G7"), (8, "C")]),
    (M5, [(0, "C")]), (M6, [(0, "F"), (8, "C")]), (M7, []), (M8, [(0, "F"), (8, "C")]),
    (M9, [(0, "C")]), (M10, [(0, "G"), (8, "C")]), (M11, []), (M12, [(0, "G7"), (8, "C")], {"repeat_end": True}),
    (M13, [(0, "C")]),
    (M14, [(0, "F")], {"repeat_start": True}), (M15, [(0, "C")]),
    (M16, [(0, "F"), (8, "F"), (12, "G")]), (M17, [(0, "Am")]),
    (M18, [(0, "F")]), (M19, [(0, "C")]),
    (M20, [(0, "Gsus4")], {"ending": (1, "start")}),
    (M21, [(0, "G")], {"ending_end": (1, "stop"), "repeat_end": True}),
    (M22, [(0, "Gsus4")], {"ending": (2, "start"), "ending_end": (2, "discontinue")}),
    (M23, [(0, "G")], {"final": True}),
]

if __name__ == "__main__":
    xml = build("예수님은 누구신가", "F.S.Miller 작사 / J.J.Rousseau 작곡", 0, MEASURES,
                subtitle="(새찬송가 96)", breaks=[5, 9, 13, 18])
    Path(__file__).with_name("예수님은누구신가.musicxml").write_text(xml, encoding="utf-8")
