"""노엘 (Noel) — HisWill Noel 앨범. Words & Music by 장진숙, Score by J.SKY (https://blog.naver.com/jskyscore)

원본: originals/노엘.jpg (589x832) 직접 전사. C장조, 3/4, ♩=78, 48마디(원본 마디 번호와 동일).
원본은 줄 끝에서 마디를 나눠 적음(2박+1박) → 해당 마디는 short 처리.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

S = {"short": True}

MEASURES = [
    # Verse (1-5)
    ("C4 2 별 | D4 2 을", [], {"short": True, "rehearsal": "Verse", "tempo": 78}),
    ("E4 2 따/우 | G4 2 라/린 | G4 6 온/보 | E4 2 동/게", [(0, "C")], {"repeat_start": True}),
    ("D4 2 방/되 | C4 2 박/리 | C4 4 사/라 | C4 2 구/우 | D4 2 유/릴", []),
    ("E4 2 위/향 | G4 2 의/한 | G4 6 아/놀 | E4 2 기/라", [(0, "Em/B")]),
    ("D4 2 를/운 | C4 2 보/계 | C4 4 고/획", [], S),
    # 6-10
    ("G4 2 무/죄 | C5 2 릎/의", [], S),
    ("B4 4 꿇/사 | A4 6 고/슬 | B4 2 경/끊", [(0, "F/A")]),
    ("A4 2 배/으 | G4 2 하/시 | G4 4 며/고 | G4 2 귀/우 | E4 2 한/릴", [(0, "Em/G")]),
    ("E4 2 예/구 | F4 2 물/원 | F4 6 드/하 | E4 2 리/시", [(0, "F")]),
    ("D4 8 네/리", [(0, "G7")], S),
    # 11-15
    ("C4 2 밤/이 | D4 2 에/제", [], S),
    ("E4 2 양/사 | G4 2 을/랑 | G4 6 치/에 | E4 2 던/서", [(0, "C")]),
    ("D4 2 목/벗 | C4 2 자/어 | C4 4 들/나 | C4 2 천/주 | D4 2 사/님", []),
    ("E4 2 의/앞 | G4 2 기/에 | G4 6 쁜/나 | E4 2 소/아", [(0, "Em/B")]),
    ("D4 2 식/가 | C4 2 듣/리 | C4 4 고/라", [], S),
    # 16-21
    ("G4 2 와/평 | C5 2 서/생", [], S),
    ("B4 2 절/주 | A4 2 하/앞 | A4 4 고/에 | C4 2 모/거 | B4 2 든/룩", [(0, "F/A")]),
    ("A4 4 영/하 | G4 4 광/게 | G4 2 하/의 | E4 2 나/롭", [(0, "Em/G")]),
    ("E4 2 님/게 | F4 2 께/살 | F4 6 돌/아 | C5 2 리/가", [(0, "F")]),
    ("D5 12 네/리 ~", [(0, "G7")]),
    ("D5 4 -/- | r 4", [], {"short": True, "double": True}),
    # Chorus (22-29)
    ("E4 2 노 ( | D4 2 - )", [], {"short": True, "rehearsal": "Chorus"}),
    ("C4 8 엘 | C4 4 노", [(0, "C")]),
    ("G4 8 엘 | C5 2 노 ( | B4 2 - )", [(0, "Em")]),
    ("A4 8 엘 | A4 4 노", [(0, "F")]),
    ("G4 8 엘 | A4 2 우 | B4 2 리", [(0, "C/E")]),
    ("C5 4 를 | B4 4 구 | A4 4 원", [(0, "Am")]),
    ("G4 8 할 | E4 2 왕 | G4 2 이", [(0, "Em/G")]),
    ("A4 4 나 | G4 4 셨 | E4 4 도", [(0, "F")]),
    # 30-35
    ("D4 8 다 | E4 2 노 ( | D4 2 - )", [(0, "G7")]),
    ("C4 8 엘 | C4 4 노", [(0, "Am")]),
    ("G4 8 엘 | E4 4 노", [(0, "Em")]),
    ("E4 4 엘 ( | F4 4 - ) | C5 4 노", [(0, "F")]),
    ("D5 8 엘 | C5 2 평 | D5 2 화", [(0, "G/F")]),
    ("E5 4 의 | D5 4 왕 | C5 4 으", [(0, "C/E")]),
    # 36-42
    ("F4 8 로 | C5 2 사 | D5 2 랑", [(0, "F")]),
    ("E5 4 의 | D5 4 왕 | C5 4 으", [(0, "C/E")]),
    ("F4 8 로 | C5 2 우 | D5 2 리", [(0, "Fm")]),
    ("E5 4 구 | D5 8 주", [(0, "Dm7")]),
    ("D5 8 나 | C5 4 셨", [(0, "G7")]),
    ("C5 12 다 ~", [(0, "C")]),
    ("C5 4 - | r 4 | C4 2 이 | D4 2 제", [],
     {"ending": (1, "start"), "ending_end": (1, "stop"), "repeat_end": True}),
    # 43-48
    ("C5 4 - | r 4 | E4 2 노 ( | D4 2 - )", [], {"ending": (2, "start"), "ending_end": (2, "discontinue")}),
    ("C4 8 엘 | C4 4 노", [(0, "C")]),
    ("G4 8 엘 | E4 4 노", [(0, "Em")]),
    ("E4 4 엘 ( | F4 4 - ) | C5 4 노", [(0, "F")]),
    ("D5 8 엘 | C5 4 노", [(0, "Ddim/F")]),
    ("C5 8 엘", [(0, "C")], {"short": True, "final": True}),
]

if __name__ == "__main__":
    xml = build("노엘", "", 0, MEASURES, beats=3, breaks=[6, 11, 16, 22, 30, 36, 43],
                spatium=1.65, vmargin=10)  # 원본처럼 한 장에 맞춤
    Path(__file__).with_name("노엘.musicxml").write_text(xml, encoding="utf-8")
