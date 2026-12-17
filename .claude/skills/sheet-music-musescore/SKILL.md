---
name: sheet-music-musescore
description: 악보 이미지(JPG/PNG)나 PDF를 보고 단선율+코드+가사 악보를 MuseScore 4(.mscz/.pdf/.png)로 전사·조옮김·재출력한다. 사용자가 악보 파일을 주며 "MuseScore로 만들어줘", "악보 옮겨줘", "악보 전사", "OMR", "D조로 바꿔줘", "PDF로 다시 뽑아줘"라고 할 때 사용.
---

# 악보 이미지/PDF → MuseScore

단선율 리드시트(멜로디 + 코드 + 1~N절 가사) 전용. 피아노 대보표·다성부 합창은 대상 아님.
기본 방식은 **직접 전사**: 원본을 확대해 읽고 → `build.py`에 토큰으로 적고 → MusicXML → MuseScore 렌더.

## 작업 위치 (sheet 저장소)

이 스킬은 악보 웹 서비스 `sheet` 저장소 안에서 쓴다. 경로는 모두 저장소 루트 기준.

| 위치 | 내용 |
|---|---|
| `originals/` | 원본 악보 이미지·PDF (git 제외, 서버에도 안 올라감) |
| `ccm/<곡>/` | 결과물: `<곡>.mscz`, `<곡>.musicxml`, `build.py`, (`style.mss`) — 서버가 이 폴더를 스캔해 목록에 표시 |
| `hymn/` | 찬송가 `.mscz` (이 스킬로 만들지 않음) |
| `choir/<곡>/` | 성가대 곡 (구조는 `ccm/<곡>/`과 같음, 웹 "성가대" 탭) |

- `ccm/<곡>/`에 넣으면 로컬 서버(`uv run server.py`) 새로고침 시 바로 목록에 나타난다 (`.mscz` 우선).
- 서버(church) 반영은 `uv run convert.py`(.mscz → .cache MusicXML) 후 `./deploy/deploy.sh`. 사용자가 요청할 때만 한다.
- 웹 화면은 MuseScore가 아니라 Verovio(`web/app.js`)가 그린다. MuseScore 스타일(.mss)은 웹 화면 배치에 영향이 없다.

## 파일

`S=.claude/skills/sheet-music-musescore/scripts` (프로젝트 루트 기준)

| 파일 | 역할 |
|---|---|
| `$S/scorexml.py` | MusicXML 빌더 (`from scorexml import build`). 토큰 문법은 아래·모듈 docstring |
| `$S/render.sh` | MusicXML/.mscz → .mscz + .pdf + .png, `--key`로 조옮김 |
| `$S/lyrics.mss` | MusicXML 입력 시 자동 적용 스타일 (가사 15pt 굵게, 첫 줄 들여쓰기 없음) |
| `$S/setstyle.py` | 기존 .mscz 스타일 값만 변경 (기본: 줄 간격 자동 벌림 끄기). 사용자 서식 보존 |
| `$S/crop.sh` | 원본 일부 잘라 확대 (sips, 추가 설치 불필요) |
| `$S/omr.sh` | Audiveris 자동 인식 (고해상도 인쇄 악보만 시도할 가치) |
| `references/example_build.py` | 예시 (감사와찬양드리며: 2절, 도돌이표, 1·2번 괄호) |

다른 예시: `ccm/생수의강/build.py` (셋잇단, `breaks`로 원본 줄 배치), `ccm/순전한나의삶의옥합/build.py` (곡별 `style.mss`, `--stretch`).
도구: MuseScore 4 `/Applications/MuseScore 4.app/Contents/MacOS/mscore` (`MSCORE` 환경변수로 변경 가능), Audiveris 5.11 `/Applications/Audiveris.app`.

## 절차

1. **전체 파악**: 원본을 Read로 보고 조표, 박자표, 마디 수, 줄당 마디 수, 절 수, 반복 기호, 코드, 제목/부제/작곡가 확인.
   이미지 폭 확인(`sips -g pixelWidth`). 1000px 미만이면 Audiveris 건너뛰고 바로 직접 전사.
   PDF 원본은 `pdftocairo -png -r 450 -f <쪽> -l <쪽> <원본.pdf> <출력>`으로 고해상도 PNG를 먼저 만든다 (저해상도 이미지로 판독하지 않기).
2. **줄별 확대 판독**: `bash $S/crop.sh <원본> ccm/<곡>/src <y0:y1,...> [--x x0:x1] [--scale 3]` → 각 PNG를 Read.
   음높이가 애매하면 해당 마디만 `--x`, `--scale 5`로 더 크게 잘라 오선(선/칸) 위치를 이미 확정된 음과 비교해 센다.
3. **build.py 작성**: `references/example_build.py`를 `ccm/<곡>/build.py`로 복사해 데이터만 교체 → `uv run --no-project ccm/<곡>/build.py`.
   마디 길이 합이 틀리면 assert가 마디 번호를 알려줌 → 그 마디 재판독.
4. **렌더**: `bash $S/render.sh ccm/<곡>/<곡>.musicxml ccm/<곡>` → `.mscz`, `.pdf`, `<곡>-1.png`.
5. **검수 (가장 중요)**: `<곡>-1.png`와 원본을 Read로 마디 단위 대조 — 음높이, 리듬, 붙임줄/이음줄, 임시표, 셋잇단,
   가사 음절 위치, 코드 위치, 반복/괄호, 줄 배치. 틀리면 3으로.
6. **정리**: `src/`, `omr/`, 내보낸 `.png`·`.pdf`, `.mscbackup/`(기존 .mscz 위에 렌더하면 MuseScore가 자동 생성) 삭제, 원본이 `ccm/`에 있으면 `originals/`로 이동. 남길 것: `.mscz`, `.musicxml`, `build.py`, `.mss`, 사용자가 만든 파일.
7. **보고**: 결과 경로, 조·박자·마디 수, 확신 없는 부분은 마디 번호로, 원본과 다르게 처리한 표기(예: `A⁷`→`A7`).

조옮김·재출력: `bash $S/render.sh ccm/<곡>/<곡>.mscz ccm/<곡> --key D` → `<곡>_D.*`
(`--key`: `C G D A E B F# C# F Bb Eb Ab Db Gb Cb`, 가까운 방향, 조표·코드명 함께. `--name`으로 파일명 지정)

## build.py 문법 (`scorexml.py`)

음표 토큰 `"피치 길이 [가사] [플래그]"`, 토큰 구분 `" | "`:
- 피치: `G#4`, `Gn4`(제자리표), `Bb3`, `r`(쉼표). 조표 임시표는 자동 적용.
- 길이(16분음표 단위): 1=16분, 2=8분, 3=점8분, 4=4분, 6=점4분, 8=2분, 12=점2분, 16=온.
  셋잇단은 뒤에 `t` (`2t`=셋잇단 8분, `4t`=셋잇단 4분), 연속 3개가 한 묶음.
- 가사: `"1절/2절"`, 한쪽만이면 `"감/"` / `"/예"`. 영어처럼 음절을 나눈 가사는 앞 음절 끝에 `-`: `"Je-"` | `"sus"` → Je - sus. 멜리스마·붙임줄로 이어 부르는 음은 가사 생략 → 빌더가 처리
  (표기 규칙: 이음줄·멜리스마로 이어지는 음에는 `"-"` 자동 기입, **붙임줄로 이어진 뒷음은 비워 둠**(같은 음 = 한 음).
  "-"는 직전 가사가 있던 절에만 들어감. 끄려면 `build(..., dash=False)`).
- 플래그: `~` 붙임줄 시작(다음 음에서 자동 종료, 화음은 모든 음에), `(` / `)` 이음줄, `^` 늘임표, `@` 괄호 음표(선택음).
- 괄호 코드 `"(Fsus4)"`는 MuseScore가 코드 기호의 괄호를 버리므로 굵은 글씨로 넣는다.
- 마디: `(토큰들, [(16분 위치, "코드")], {옵션})` — 옵션 `repeat_start`, `repeat_end`,
  `ending=(1, "start")`, `ending_end=(1, "stop"|"discontinue")`, `final`, `double`(마디 끝 겹세로줄),
  `time=(2, 4)`(박자 변경), `key=2`(조 변경), `segno`/`ds="D.S. al Fine"`(+`ds_at=16분 위치` — 마디 끝 문구가 잘릴 때), `coda`(마디 앞 𝄌), `fine=12`(그 16분 위치 음표 위 Fine),
  `dc="D.C. al Fine"` + `dc_at=12`(붙일 음표 위치 — 마디 끝 문구가 오른쪽 여백 밖으로 잘릴 때).
- 코드: `E`, `C#m`, `F#m7`, `Emaj7`, `E7`, `C#7b9`, `A/B`, `D#7/G`, `sus4`, `dim`, `aug`, `6`, `m6`. 위치는 음표 시작점이어야 함.
- `build(title, composer, fifths, MEASURES, subtitle=None, per_line=4, breaks=None)`:
  `fifths` = 조표 #개수(♭은 음수), `composer` 없으면 `""`,
  `breaks=[새 줄 시작 마디 번호, ...]` — 마디마다 음표 밀도가 들쭉날쭉하면 원본 줄 배치를 그대로 재현(가사 비좁음 방지).
- 페이지: A4, 좌우 여백 10mm·상하 15mm, 제목·부제·작곡가는 상단 credit으로 배치 (빌더가 처리).

## 줄 간격 (행간)

- 기본: 줄 사이는 **겹치지 않는 최소 간격**으로 촘촘하게 붙이고, 남는 공간은 페이지 아래 여백으로 둔다.
  `lyrics.mss`의 `enableVerticalSpread=0`이 담당 (MuseScore 기본값은 페이지를 채우려고 줄 사이를 크게 벌림).
- 곡별 `--style` 파일을 쓸 때도 `<enableVerticalSpread>0</enableVerticalSpread>`을 넣는다.
- 이미 만든 .mscz: `uv run --no-project $S/setstyle.py ccm/<곡>/<곡>.mscz` (다시 빌드하지 않아 사용자가 고친 서식 유지).
- 검수 때 줄 경계를 확대해 앞 줄 가사와 다음 줄의 코드·도돌이 괄호·문구(`text=`, Coda 등)가 겹치는지 확인.
  겹치면 `setstyle.py <곡>.mscz minSystemDistance=10`처럼 최소 간격(sp, 기본 8.5)만 조금 늘린다.

## 주의

- 원본 이미지/PDF는 수정·삭제 금지. 원본(웹에서 받은 것 포함)은 `originals/<곡>.<확장자>`로 두고 `ccm/`에 넣지 않는다.
  `originals/`는 `.gitignore`로 커밋에서 제외된다.
- `ccm/<곡>/`에는 최종 결과물만: `.mscz`, `.musicxml`, `build.py`, 스타일(`.mss`), 사용자가 만든 파일. 내보낸 PDF·이미지는 검수용으로만 쓰고 지운다(사용자가 요청하면 그때 내보냄).
- 사용자가 MuseScore에서 직접 고친 `.mscz`가 있으면 `build.py`로 재생성 금지(덮어씀). 그 `.mscz`를 `render.sh` 입력으로 쓰면 서식 보존.
- 악보 상단에는 **제목만** 넣는다. 작사·작곡·편곡·채보자, 부제(찬송가 번호, 성경 구절, 영문 제목 등)는 넣지 않는다
  → `build(title, "", fifths, MEASURES, ...)`, `subtitle` 생략. 출처·작곡가는 build.py docstring에만 기록.
- 예배 진행용 라벨("2번반복", "벌스 1,2절 후 코러스" 같은 콘티 메모, 보통 색 박스)은 악보에 넣지 않는다.
  연주 지시("2번째는 한 옥타브 위로" 등)는 원본대로 `text=`로 넣는다.
- 원본의 코드·가사는 그대로 옮긴다. 음악적으로 이상해 보여도 고치지 말고 사용자에게 질문.
- 같은 가사가 반복되는 구간도 선율·종지가 다를 수 있음 → 반복 구간은 마디마다 확대 확인.
- **근사·단순화 금지**: 전주·간주·반주 화음처럼 빽빽한 부분도 마디마다 확대해 구성음·리듬·쉼표를 한 음씩 확인해 옮긴다.
  "대략 이런 패턴" 식으로 한 화음을 반복해 넣지 않는다 (박 안에서 화음이 바뀌는 경우가 많음).
  음높이가 애매하면 오선 위치를 픽셀로 재서 확정하고, 렌더 결과를 원본과 같은 구간끼리 나란히 잘라 대조한다.
  끝내 표현 못 한 표기는 보고에 마디 번호와 함께 적는다.
- Audiveris: OCR 언어팩 없음 → 가사·코드 인식 안 됨. 저해상도·손글씨는 거의 실패. 결과는 항상 검수 필요.
