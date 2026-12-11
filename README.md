# 악보

찬송가·CCM·성가대 악보를 웹에서 보고, 조를 바꿔 PDF/PNG로 내려받는 서비스.

## 실행

```bash
uv run server.py              # http://localhost:8000
uv run server.py --port 9000
```

- Python 표준 라이브러리만 사용 (설치할 패키지 없음). 악보 엔진(Verovio)·PDF(jsPDF)는 브라우저가 CDN에서 받으므로 인터넷 연결 필요.
- `.mscz` 악보를 쓰려면 MuseScore 4가 설치돼 있어야 한다 (`/Applications/MuseScore 4.app` 자동 탐지, 다른 경로는 `MSCORE=/경로/mscore`).
- 기본으로 `0.0.0.0`에 열리므로 같은 와이파이의 휴대폰에서 `http://<이 컴퓨터 IP>:8000`으로 접속 가능. 내 컴퓨터에서만 쓰려면 `--host 127.0.0.1`.

## 서버에 올리기

```bash
./deploy/deploy.sh            # https://sheet.nokponch.org (church 서버)
```

- 코드·악보·`.cache/`를 서버 `~/sheet`로 복사하고 Docker 컨테이너 `sheet`(127.0.0.1:8010, 재부팅 시 자동 시작)로 띄운다.
- 서버에는 MuseScore가 없으므로 `.mscz`는 로컬에서 변환된 `.cache/`를 그대로 쓴다. 악보를 추가·수정했으면 로컬에서 `uv run convert.py`로 변환한 뒤 배포한다 (변환 안 된 파일이 있으면 스크립트가 멈춘다).
- nginx 설정(`deploy/nginx-sheet.conf`)은 처음 한 번만 sudo로 적용한다 — 스크립트가 명령을 출력한다.

## 악보 넣기

```
hymn/001.mscz                         ← 파일을 바로 넣어도 되고
ccm/생수의강/생수의강.musicxml          ← 곡 폴더에 넣어도 됨 (.mscz 우선)
choir/주예수나의산소망/주예수나의산소망.mscz ← 성가대 곡
```

- 지원 형식: `.mscz`(MuseScore), `.musicxml`/`.xml`. 넣고 새로고침하면 목록에 바로 나타난다.
- `.mscz`는 MuseScore로 MusicXML 변환 후 `.cache/`에 보관 (서버 시작 시 백그라운드로 미리 변환, 곡당 약 1초). `.cache/`는 지워도 다시 생긴다.
- 제목·작사/작곡·원조는 악보 파일에서 읽는다. 제목이 `300장 내 맘이 낙심되며`처럼 시작하거나 파일 이름이 숫자면 장 번호로 쓴다.

## 구성

| 파일 | 역할 |
|---|---|
| `convert.py` | 서버 없이 `.mscz` → `.cache/` 변환 (`--force` 전부 다시, 파일/폴더 지정 가능) |
| `server.py` | 정적 파일, `/api/songs`(폴더 스캔), `/score/…`(MusicXML 제공, mscz 변환) |
| `web/index.html`, `web/style.css` | 화면 |
| `web/app.js` | 목록·검색, Verovio로 렌더링·조옮김, PDF/PNG 내보내기 |

## 기능

- 목록: 전체/찬송가/CCM/성가대 탭, 찬송가는 장 번호순. 제목·작사/작곡자·장 번호·초성(`ㅅㅅㅇㄱ`) 검색. `/` 키로 검색창, ↑↓·Enter로 선택
- 조 변경: 12개 키 중 선택(점 = 원조), ♭/♯ 버튼(또는 ←/→ 키)으로 반음씩, 같은 키에서 낮게/높게 음역 선택. 코드 기호도 함께 옮겨짐
- 곡마다 마지막에 고른 조를 기억해 목록에 `A → G`처럼 표시
- 주소(`#song=hymn/300&shift=-2`)를 공유하면 받은 사람도 같은 조로 열림
- 레이아웃: MuseScore와 같게 보인다 — 용지 크기·여백·악보 크기는 악보 파일 설정을, 한 줄의 마디 수와 페이지 나눔은 MuseScore가 정한 그대로 따른다. 조를 바꿔 임시표가 늘어 한 줄이나 한 페이지에 안 들어가면 간격만 조금 좁힌다
- 다운로드: PDF(악보 파일의 용지 크기, 보통 A4, 300dpi), PNG(여러 장이면 세로로 이어 붙인 한 장)
