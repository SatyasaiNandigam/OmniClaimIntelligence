#!/usr/bin/env bash
# Regenerate the whole pack.  Usage: bash build_all.sh <output_dir>
# Needs: python3 with reportlab, pillow, pypdf; poppler-utils (pdftoppm, pdftotext, pdfinfo)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${1:?usage: bash build_all.sh <output_dir>}"
rm -rf "$OUT"; mkdir -p "$OUT"
python3 "$HERE/build_pdfs.py" "$OUT"
python3 "$HERE/build_expected.py" "$OUT"
python3 "$HERE/build_docs.py" "$OUT"
rm -f "$OUT/_files.json"
echo "Pack written to $OUT"
