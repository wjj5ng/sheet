#!/usr/bin/env bash
# 악보 이미지/PDF → MusicXML(Audiveris) → .mscz/PDF/PNG(MuseScore 4)
# 사용법: omr.sh <input.pdf|png|jpg> [output_dir]
set -euo pipefail

AUDIVERIS="/Applications/Audiveris.app/Contents/MacOS/Audiveris"
MSCORE="/Applications/MuseScore 4.app/Contents/MacOS/mscore"

in="${1:?input file required}"
name="$(basename "${in%.*}")"
out="${2:-ccm/$name}"
mkdir -p "$out/omr"

# 1) OMR: MusicXML 추출 (.mxl, 여러 movement면 .mvtN.mxl 여러 개)
"$AUDIVERIS" -batch -transcribe -export -output "$out/omr" -- "$in"

shopt -s nullglob
mxls=("$out/omr/$name"*.mxl)
if [ ${#mxls[@]} -eq 0 ]; then
  echo "ERROR: Audiveris produced no MusicXML. Check $out/omr/*.log" >&2
  exit 1
fi

# 2) MuseScore 변환: .mscz + PDF + 페이지별 PNG(원본과 비교용)
for mxl in "${mxls[@]}"; do
  base="$(basename "${mxl%.mxl}")"
  "$MSCORE" "$mxl" -o "$out/$base.mscz"
  "$MSCORE" "$mxl" -o "$out/$base.pdf"
  "$MSCORE" "$mxl" -o "$out/$base.png" -r 150
  echo "OK: $out/$base.mscz"
done
