"""천사들의 노래가 (Words & Music by 심형진) — 원본 이미지 직접 전사. (찬송가 125장과 다른 CCM)

원본: originals/천사들의노래가.jpeg (588×832)
G장조, 4/4, 34마디.
  1~8   절 (도돌이, 가사 4줄)
  9~19  후렴 (𝄋, 도돌이, 1·2번 괄호 16·17마디, 18마디 Fine)
  20~25 간주 (쉼 6마디)
  26~34 브리지 (26~33 도돌이 "Play 4 times", 34마디 D.S. al Fine)

만드는 순서 (저장소 루트에서, S=.claude/skills/sheet-music-musescore/scripts, D=ccm/천사들의노래가):
  uv run --no-project $D/build.py
  bash $S/render.sh $D/천사들의노래가.musicxml $D --stretch "20=0.6,21=0.6,22=0.6,23=0.6,24=0.6,25=0.6"
  uv run --no-project $S/setstyle.py $D/천사들의노래가.mscz minSystemDistance=10
  uv run --no-project $D/build.py --mscz
  bash $S/render.sh $D/천사들의노래가.mscz $D    # 검수용 PDF·PNG
"""
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402

REST = "r 16"

M = [
    # 1~4
    ("D4 2 1.천/모/2.구/오 | G4 4 사/든/유/늘 | A4 4 들/만/안/나 | G4 4 의/물/에/신 | A4 2 노/기/누/구 ~", [(0, "G")]),
    ("A4 2 | G4 4 래/뻐/이/주 | D4 2 가/해/신/는 ~ | D4 4 | r 4", []),
    ("D4 2 하/산/어/영 | G4 4 늘/과/린/원 | A4 4 에/들/아/하 | G4 4 서/이/기/신 | A4 2 울/노/예/왕 ~", [(0, "C")]),
    ("A4 2 | G4 4 리/래/수/이 | B4 2 네/해/께/라 ~ | B4 4 | r 4", []),
    # 5~8
    ("E4 2 모/아/우/세 | A4 4 두/름/리/상 | B4 4 소/다/들/모 | A4 4 리/운/도/든 | B4 2 높/노/다/나 ~", [(0, "Am7")]),
    ("B4 2 | A4 4 여/래/함/라 | E4 2 서/가/께/들 | r 2 | G4 2 주/온/기/기 | G4 2 의/세/쁜/뻐 | G4 2 나/상/찬/화 ~", []),
    ("G4 2 | G4 4 심/에/송/답 | G4 4 전/퍼/부/하 | A4 4 하/지/르/여 | A4 2 세/네/자/라 ~", [(0, "C/D")]),
    ("A4 12 | r 4", [(0, "D")], {"repeat_end": True}),
    # 9~12 후렴
    ("C5 6 산/하 | B4 4 위/늘 | A4 4 에/엔 | A4 2 올/영 ~ (", [(0, "G")], {"repeat_start": True, "segno": True}),
    ("A4 4 | G4 2 ) | G4 2 라/광 ~ | G4 4 | r 4", []),
    ("C5 4 예/온 | B4 2 수/땅 | B4 4 나/위 | A4 4 심/에 | A4 2 전/평 ~ (", [(0, "Em7")]),
    ("A4 2 | G4 4 ) 하/- | G4 2 세/화 | r 2 | G4 2 온/만 | F4 2 세/왕 | G4 2 상/의 ~", [(0, "G/D")]),
    # 13~19
    ("G4 8 | r 2 | A4 2 구/왕 | B4 2 세/되 | G4 2 주/신 ~", [(0, "C")]),
    ("G4 8 | r 6 | G4 2 이/", [(0, "G/B")]),
    ("B4 4 땅/예 | A4 2 에/수 | A4 4 오/그리 | G4 2 심/스 ( | A4 2 ) | A4 2 을/도 ~", [(0, "Am7")]),
    ("A4 12 | r 4", [(0, "D")], {"ending": (1, "start"), "ending_end": (1, "stop"), "repeat_end": True}),
    ("A4 8 /- | r 2 | G4 2 /선 | F4 2 /포 | G4 2 /해 ~", [(0, "D")], {"ending": (2, "start"), "ending_end": (2, "discontinue")}),
    ("G4 12 | r 4", [(0, "C")], {"fine": 12, "double": True}),
    (REST, []),
    # 20~25 간주
    (REST, [(0, "G/B")]),
    (REST, []),
    (REST, [(0, "Gm7/Bb")]),
    (REST, []),
    (REST, [(0, "Am7")]),
    (REST, []),
    # 26~34 브리지
    ("G4 6 영 | G4 4 광 | F4 4 을 | G4 2 주 ~", [(0, "C")], {"repeat_start": True}),
    ("G4 2 | F4 4 님 | A4 2 께 | A4 4 | r 4", []),
    ("B4 4 높 | A4 2 이 | A4 4 계 | G4 4 신 | G4 2 주 ~", [(0, "G/B")]),
    ("G4 2 | F4 4 님 | D4 2 께 | D4 4 | r 4", []),
    ("G4 4 찬 | F4 2 양 | G4 4 받 | F4 4 기 | G4 2 합 ~", [(0, "Am7")], {"text": "(Gm7/B♭) (last time play)"}),
    ("G4 2 | F4 4 당 | G4 2 한 ~ | G4 4 | r 2 | G4 2 주", []),
    ("G4 2 경 | A4 4 배 | B4 4 하 ( | A4 2 ) | A4 2 여 | A4 2 라 ~", [(0, "C")]),
    ("A4 12 | r 4", [(0, "D")], {"repeat_end": True}),
    (REST, [], {"ds": "D.S. al Fine", "ds_at": 0, "double": True}),
]


def patch(xml, number, old, new):
    """빌더에 없는 표기를 해당 마디 XML에 덧붙인다."""
    head, tag, tail = xml.partition(f'<measure number="{number}">')
    body, end, rest = tail.partition("</measure>")
    assert tag and old in body, (number, old)
    return head + tag + body.replace(old, new, 1) + end + rest


def make():
    xml = build("천사들의 노래가", "", 1, M, breaks=[5, 9, 13, 20, 30], spatium=1.5, vmargin=10)
    # 절 번호: 토큰에 공백을 넣을 수 없어 "1.천" → "1. 천"
    xml = xml.replace("<text>1.천</text>", "<text>1. 천</text>").replace("<text>2.구</text>", "<text>2. 구</text>")
    # 원본처럼 Fine·D.S. al Fine은 오선 아래
    fine = '<direction placement="above"><direction-type><words font-style="italic">Fine</words>'
    xml = patch(xml, 18, fine, fine.replace("above", "below"))
    ds = '<direction placement="above"><direction-type><words font-style="italic">D.S. al Fine</words>'
    xml = patch(xml, 34, ds, ds.replace("above", "below"))
    # 33마디 "Play 4 times" (쉼표 위, 4회 연주)
    rest = "<note><rest/>"
    xml = patch(xml, 33, rest, '<direction placement="above"><direction-type><words font-style="italic">Play 4 times'
                '</words></direction-type></direction>' + rest)
    return patch(xml, 33, '<repeat direction="backward"/>', '<repeat direction="backward" times="4"/>')


def patch_mscz(mscz):
    """렌더한 .mscz 보정: ① 2번 괄호 첫 음(17마디 A4)으로 들어오는 붙임줄 (MusicXML로는 전달되지 않음)
    ② 9마디 𝄋을 원본처럼 코드 왼쪽으로 옮김 (위에 두면 윗줄 4번째 가사와 겹침)."""
    with zipfile.ZipFile(mscz) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]
    with zipfile.ZipFile(mscz, "w", zipfile.ZIP_DEFLATED) as z:
        for info, data in items:
            if info.filename.endswith(".mscx"):
                parts = data.decode("utf-8").split("<Measure")
                assert "<PartialTie>" not in parts[17] and "<pitch>69</pitch>" in parts[17]
                parts[17] = parts[17].replace("<Note>", "<Note><PartialTie><partialSpannerDirection>incoming"
                                              "</partialSpannerDirection></PartialTie>", 1)
                segno = "<text><sym>segno</sym></text>"
                assert segno in parts[9]
                parts[9] = parts[9].replace(segno, '<autoplace>0</autoplace><offset x="-2.2" y="-2.6"/>' + segno, 1)
                data = "<Measure".join(parts).encode("utf-8")
            z.writestr(info, data)


if __name__ == "__main__":
    if sys.argv[1:] == ["--mscz"]:  # render.sh 다음에 실행
        patch_mscz(Path(__file__).with_name("천사들의노래가.mscz"))
        sys.exit()
    out = Path(__file__).with_name("천사들의노래가.musicxml")
    out.write_text(make(), encoding="utf-8")
    print(out)
