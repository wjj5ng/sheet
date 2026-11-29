---
name: release
description: sheet 저장소의 변경을 커밋·푸시하고 church 서버에 배포한다 (convert.py → deploy.sh → 서버 확인). 사용자가 /release를 입력했을 때만 실행.
disable-model-invocation: true
argument-hint: "[커밋 메시지 (생략하면 변경 내용으로 작성)]"
---

# 커밋 → 푸시 → 서버 배포

사용자가 `/release`를 입력하면 아래를 **한 번에** 끝까지 진행한다. 중간에 확인을 묻지 않는다
(입력 자체가 승인). 단, 아래 "멈출 때"에 해당하면 그 자리에서 멈추고 한국어로 알린다.
진행 중 상태 안내와 최종 보고는 모두 한국어로 한다.

## 1. 점검

```bash
git status --short && git branch --show-current && git log --oneline -3
```

- 브랜치가 `main`이 아니면 멈추고 어느 브랜치로 진행할지 묻는다.
- 변경이 없으면 2~3단계는 건너뛰고 4단계(변환·배포)만 한다. 단, `origin/main`보다 앞선 커밋이 있으면 3단계 푸시는 한다.
- 커밋하면 안 되는 파일이 보이면 그 파일은 빼고 사용자에게 알린다:
  `originals/`(원본 악보, .gitignore 대상), `.cache/`, 내보낸 `*.pdf`·`*.png`, `.mscbackup/`, 비밀정보(.env, 키 파일), `.claude/settings.local.json`.
- `ccm/<곡>/` 안에 결과물(`.mscz`, `.musicxml`, `build.py`, `.mss`) 말고 검수용 파일(`src/`, `*.png`, `*.pdf`)이 남아 있으면 커밋에서 빼고 알린다.

## 2. 커밋

- `git diff`(새 파일은 내용)를 보고 무엇이 바뀌었는지 파악한다.
- 커밋 메시지: `$ARGUMENTS`가 있으면 그것을 제목으로 쓰고, 없으면 기존 로그처럼 **한국어** 한 줄 제목을 직접 쓴다
  (예: "예수를 깊이 생각하면 악보 추가", "조옮김 시 곡 중간 전조 조표 보정"). 변경이 여러 갈래면 본문에 `- ` 목록으로 요약.
- 파일은 이름을 지정해 `git add` 한다 (`git add -A` 금지).
- 메시지 끝에 시스템이 알려 준 Co-Authored-By 줄을 붙인다.

## 3. 푸시

```bash
git push origin main
```

거절되면(원격이 앞섬) 멈추고 알린다. 강제 푸시·rebase는 하지 않는다.

## 4. 변환·배포

```bash
uv run convert.py            # .mscz → .cache/ MusicXML (서버에는 MuseScore가 없음)
./deploy/deploy.sh           # rsync → Docker 재시작 → 서버 응답 확인
```

- `convert.py`가 실패한 곡이 있으면 배포하지 말고 멈춘다.
- `deploy.sh`가 "변환 안 됨" 경고로 멈추면 `FORCE=1`을 쓰지 말고 원인을 확인해 알린다.
- deploy.sh는 1~2분 걸릴 수 있으니 timeout을 넉넉히(300000) 준다.

## 5. 확인

이번에 추가·수정한 곡이 있으면 서버 목록에 나오는지 확인한다:

```bash
ssh jay@church 'curl -s 127.0.0.1:8010/api/songs' | grep -o '<곡 이름 일부>[^"]*'
```

## 6. 보고 (한국어)

- 커밋 해시·제목, 푸시 결과
- 변환 결과(성공/실패 수), 배포 결과(서버 응답), 주소 https://sheet.nokponch.org
- 커밋에서 뺀 파일이나 건너뛴 단계가 있으면 그 이유
