"""예수님만을 더욱 사랑 (강명식) — 20261129.pdf 6쪽 직접 전사.
1절 F → 2절 G → 3절 A, 절마다 같은 선율을 전조. 원본처럼 줄 끝 2분음표(4·14·24마디)와
다음 줄 첫 4개 8분음표(5·15·25마디)를 각각 2박짜리 마디로 두고, 첫 마디는 번호 0(원본 마디 번호와 일치).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude/skills/sheet-music-musescore/scripts"))
from scorexml import build  # noqa: E402


def section(T, L, M, B, lyr):
    """T=으뜸음, L=그 아래 음, M=2음 아래, B=3음 아래. lyr: 마디별 가사 목록 4·6·4·6·4·6·4·6개"""
    a, b, c, d, e, f, g, h = lyr
    return [
        f"r 8 | {T} 2 {a[0]} | {L} 2 {a[1]} | {L} 2 {a[2]} | {T} 2 {a[3]}",
        f"{M} 4 {b[0]} ~ | {M} 2 | {M} 2 {b[1]} | {M} 4 {b[2]} | {B} 2 {b[3]} | {B} 2 {b[4]} ~",
        f"{B} 8 | {T} 2 {c[0]} | {L} 2 {c[1]} | {L} 2 {c[2]} | {T} 2 {c[3]}",
        f"{M} 4 {d[0]} ~ | {M} 2 | {M} 2 {d[1]} | {M} 4 {d[2]} | {L} 2 {d[3]} | {T} 2 {d[4]} ~",
        f"{T} 8",
        f"{T} 2 {e[0]} | {L} 2 {e[1]} | {L} 2 {e[2]} | {T} 2 {e[3]}",
        f"{M} 4 {f[0]} ~ | {M} 2 | {M} 2 {f[1]} | {M} 4 {f[2]} | {B} 2 {f[3]} | {B} 2 {f[4]} ~",
        f"{B} 8 | {T} 2 {g[0]} | {L} 2 {g[1]} | {L} 2 {g[2]} | {T} 2 {g[3]}",
        f"{M} 4 {h[0]} ~ | {M} 2 | {M} 2 {h[1]} | {M} 4 {h[2]} | {L} 2 {h[3]} | {T} 2 {h[4]} ~",
        f"{T} 16",
    ]


def lyr(*parts):
    return [p.split() for p in parts]


V1 = lyr("1.예 수 님 만", "을 더 욱 사 랑", "날 이 갈 수", "록 더 욱 사 랑",
         "고 난 이 와", "도 더 욱 사 랑", "내 삶 의 고", "백 더 욱 사 랑")
V2 = lyr("2.주 님 한 분", "만 더 욱 사 랑", "그 무 엇 보", "다 더 욱 사 랑",
         "그 누 구 보", "다 더 욱 사 랑", "내 영 의 고", "백 더 욱 사 랑")
V3 = lyr("3.나 사 는 동", "안 더 욱 사 랑", "숨 질 때 에", "도 더 욱 사 랑",
         "저 천 국 에", "서 더 욱 사 랑", "신 부 의 고", "백 더 욱 사 랑")

S1 = section("F4", "E4", "D4", "C4", V1)
S2 = section("G4", "F#4", "E4", "D4", V2)
S3 = section("A4", "G#4", "F#4", "E4", V3)


def chords(I, V7, Ib3, IV, Ib5, ii7, V, vi7):
    """절마다 같은 코드 진행 (I, V7, I/3음, IV, I/5음, ii7, V, vi7)"""
    return [
        [(0, V7), (8, I), (12, Ib3)], [(0, IV)], [(0, Ib3)], [(0, ii7), (12, V)], [(0, vi7)],
        [(4, Ib5)], [(0, IV)], [(0, Ib3)], [(0, ii7), (12, V)], [(0, I)],
    ]


C1 = chords("F", "C7", "F/A", "Bb", "F/C", "Gm7", "C", "Dm7")
C2 = chords("G", "D7", "G/B", "C", "G/D", "Am7", "D", "Em7")
C3 = chords("A", "E7", "A/C#", "D", "A/E", "Bm7", "E", "F#m7")

MEASURES = []
for sec, ch, key in ((S1, C1, -1), (S2, C2, 1), (S3, C3, 3)):
    for k, (notes, cs) in enumerate(zip(sec, ch)):
        opt = {}
        if k == 0 and key != -1:
            opt["key"] = key
        if k in (4, 5):
            opt["short"] = True
        MEASURES.append((notes, cs, opt))
MEASURES[0][2]["pickup"] = True  # 원본 마디 번호가 0부터 (둘째 줄 5, 넷째 줄 15, 여섯째 줄 25)
MEASURES[-1][2]["final"] = True

if __name__ == "__main__":
    xml = build("예수님만을 더욱 사랑", "강명식", -1, MEASURES, breaks=[6, 11, 16, 21, 26])
    Path(__file__).with_name("예수님만을더욱사랑.musicxml").write_text(xml, encoding="utf-8")
