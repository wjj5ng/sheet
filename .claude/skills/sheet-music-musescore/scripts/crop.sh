#!/usr/bin/env bash
# 악보 이미지 일부를 잘라 확대 저장 (macOS sips, 추가 설치 불필요) — 판독 정확도 향상용
# 사용법: crop.sh <image> <out_dir> <y0:y1[,y0:y1...]> [--x x0:x1] [--scale 3]
#   예) crop.sh 원본.jpeg src 100:180,180:260          # 줄 단위 2장
#       crop.sh 원본.jpeg src 100:180 --x 0:220 --scale 5  # 특정 마디만 크게
#   출력: <out_dir>/crop_<y0>-<y1>[_<x0>-<x1>].png
set -euo pipefail

img="${1:?image required}"; out="${2:?out_dir required}"; ys="${3:?y ranges required}"; shift 3
xr="" scale=3
while [ $# -gt 0 ]; do
  case "$1" in
    --x) xr="$2"; shift 2 ;;
    --scale) scale="$2"; shift 2 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

W=$(sips -g pixelWidth "$img" | awk '/pixelWidth/{print $2}')
x0=0 x1=$W
if [ -n "$xr" ]; then x0=${xr%:*}; x1=${xr#*:}; fi
mkdir -p "$out"

IFS=, read -ra ranges <<< "$ys"
for r in "${ranges[@]}"; do
  y0=${r%:*}; y1=${r#*:}
  h=$((y1 - y0)); w=$((x1 - x0))
  f="$out/crop_${y0}-${y1}${xr:+_${x0}-${x1}}.png"
  sips -s format png -c "$h" "$w" --cropOffset "$y0" "$x0" "$img" --out "$f" >/dev/null
  sips -z $((h * scale)) $((w * scale)) "$f" >/dev/null
  echo "$f"
done
