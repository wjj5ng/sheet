#!/usr/bin/env bash
# 악보 서비스를 church 서버에 올린다.
#   ./deploy/deploy.sh
#
# - 코드와 악보, 로컬에서 변환해 둔 .cache/(MusicXML)를 ~/sheet 로 복사한다.
#   서버에는 MuseScore가 없으므로 .mscz는 반드시 로컬에서 먼저 변환돼 있어야 한다
#   (로컬에서 `uv run convert.py`로 변환). rsync -a로 수정 시각을 유지해 캐시가 최신으로 인식된다.
# - Docker 컨테이너 "sheet"로 127.0.0.1:8010 에 띄운다 (재부팅 시 자동 시작).
# - nginx(sheet.nokponch.org → 127.0.0.1:8010) 설정은 처음 한 번만 sudo로 적용 (아래 출력 참고).
set -euo pipefail

HOST="${HOST:-jay@church}"
DIR="${DIR:-sheet}"   # 서버 홈 기준 경로
PORT="${PORT:-8010}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# 변환 안 된 .mscz가 있으면 서버에서는 열리지 않으므로 미리 알린다
stale=0
while IFS= read -r -d '' src; do
  out=".cache/${src%.mscz}.musicxml"
  if [[ ! -f "$out" || "$out" -ot "$src" ]]; then echo "[경고] 변환 안 됨: $src"; stale=1; fi
done < <(find hymn ccm choir -name '*.mscz' -not -path '*/.mscbackup/*' -print0)
if (( stale )); then
  echo "로컬에서 'uv run convert.py'로 변환한 뒤 다시 실행하세요. (그대로 진행하려면 FORCE=1)"
  [[ "${FORCE:-0}" == 1 ]] || exit 1
fi

echo "[1/3] 파일 복사 → $HOST:~/$DIR"
rsync -az --delete \
  --exclude '.DS_Store' --exclude '.mscbackup' --exclude '__pycache__' --exclude '.git' --exclude 'data' \
  server.py README.md web hymn ccm choir .cache deploy "$HOST:$DIR/"

echo "[2/3] 컨테이너 재시작"
ssh "$HOST" bash -s -- "$DIR" "$PORT" <<'EOF'
set -euo pipefail
DIR="$HOME/$1"; PORT="$2"
docker rm -f sheet >/dev/null 2>&1 || true
docker run -d --name sheet --restart unless-stopped \
  -p "127.0.0.1:${PORT}:8000" \
  -v "$DIR:/app" -w /app \
  python:3.12-slim python -u server.py --host 0.0.0.0 --port 8000 >/dev/null
for i in $(seq 1 30); do
  if curl -fs "http://127.0.0.1:${PORT}/api/songs" -o /dev/null; then echo "서버 응답 OK (127.0.0.1:${PORT})"; exit 0; fi
  sleep 1
done
echo "서버가 응답하지 않습니다:"; docker logs --tail 50 sheet; exit 1
EOF

echo "[3/3] nginx"
if ssh "$HOST" test -e /etc/nginx/sites-enabled/sheet; then
  echo "nginx 설정 이미 있음 → https://sheet.nokponch.org"
else
  echo "처음 한 번만 아래 명령으로 nginx 설정을 적용하세요 (sudo 비밀번호 필요):"
  echo "  ssh -t $HOST 'sudo cp ~/$DIR/deploy/nginx-sheet.conf /etc/nginx/sites-available/sheet && sudo ln -sf /etc/nginx/sites-available/sheet /etc/nginx/sites-enabled/sheet && sudo nginx -t && sudo systemctl reload nginx'"
fi
