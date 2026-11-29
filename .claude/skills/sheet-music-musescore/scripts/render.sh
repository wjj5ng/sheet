#!/usr/bin/env bash
# MusicXML/.mscz → .mscz + .pdf + .png (가사 스타일 적용, 선택적으로 조옮김)
# 사용법: render.sh <input.musicxml|.mxl|.mscz> [output_dir] [--key D] [--name 파일명]
#   --key  : 목표 조 (C G D A E B F# C# F Bb Eb Ab Db Gb Cb). 가까운 방향으로 옮김, 코드명 포함
#   --style: 기본 lyrics.mss 대신 쓸 스타일 파일 (곡별 글자 크기·간격 조정용, MusicXML 입력 시만)
#   --stretch "16=2.2,30=1.6" : 해당 마디 폭 늘리기 (코드 글자끼리 부딪혀 코드가 위로 뜰 때, stretch.py)
#   --name : 출력 파일 기본 이름 (기본: 입력 파일명, 조옮김 시 "<이름>_<조>")
# 환경변수 MSCORE 로 MuseScore 실행 파일 지정 가능 (기본: PATH의 mscore → macOS 앱 경로)
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
in="${1:?input file required}"; shift
out="."
if [ $# -gt 0 ] && [ "${1#--}" = "$1" ]; then out="$1"; shift; fi
key="" name="" mss="$here/lyrics.mss" stretch=""
while [ $# -gt 0 ]; do
  case "$1" in
    --key) key="$2"; shift 2 ;;
    --name) name="$2"; shift 2 ;;
    --style) mss="$2"; shift 2 ;;
    --stretch) stretch="$2"; shift 2 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

if [ -z "${MSCORE:-}" ]; then
  if command -v mscore >/dev/null 2>&1; then MSCORE="$(command -v mscore)"
  elif [ -x "/Applications/MuseScore 4.app/Contents/MacOS/mscore" ]; then MSCORE="/Applications/MuseScore 4.app/Contents/MacOS/mscore"
  else echo "ERROR: MuseScore not found (set MSCORE)" >&2; exit 1; fi
fi
# 리눅스에서는 항상 offscreen 으로 실행 (데스크톱 DISPLAY 가 있어도 창 없이 변환).
# QT_QPA_PLATFORM 과 MU_QT_QPA_PLATFORM 둘 다 지정해야 함 — 하나만이면 xcb 로 떠서 abort
if [ "$(uname)" = "Linux" ]; then
  export QT_QPA_PLATFORM=offscreen MU_QT_QPA_PLATFORM=offscreen
fi

base="$(basename "$in")"; base="${base%.*}"
name="${name:-$base${key:+_$key}}"
mkdir -p "$out"

transpose=()
if [ -n "$key" ]; then
  case "$key" in
    Cb) k=-7 ;; Gb) k=-6 ;; Db) k=-5 ;; Ab) k=-4 ;; Eb) k=-3 ;; Bb) k=-2 ;; F) k=-1 ;;
    C) k=0 ;; G) k=1 ;; D) k=2 ;; A) k=3 ;; E) k=4 ;; B) k=5 ;; F#) k=6 ;; C#) k=7 ;;
    *) echo "unknown key: $key" >&2; exit 2 ;;
  esac
  transpose=(--transpose "{\"mode\":\"to_key\",\"direction\":\"closest\",\"targetKey\":$k,\"transposeKeySignatures\":true,\"transposeChordNames\":true,\"useDoubleSharpsFlats\":false}")
fi

run() { "$MSCORE" "$@" 2>/dev/null; }
# .mscz 입력은 이미 스타일이 들어 있으므로 -S 생략 (사용자가 MuseScore에서 바꾼 서식 보존)
style=()
case "$in" in *.mscz) ;; *) style=(-S "$mss") ;; esac

run ${style[@]+"${style[@]}"} "$in" ${transpose[@]+"${transpose[@]}"} -o "$out/$name.mscz"
[ -n "$stretch" ] && uv run --no-project "$here/stretch.py" "$out/$name.mscz" "$stretch"
# PDF/PNG 는 방금 만든 .mscz 에서 뽑아 결과 일치 보장
run "$out/$name.mscz" -o "$out/$name.pdf"
run "$out/$name.mscz" -o "$out/$name.png" -r 150
# 한글 파일명은 mscore가 만든 이름(NFD)과 글롭(NFC)이 달라 매칭이 안 될 수 있음 → 디렉터리째 출력
ls "$out"
