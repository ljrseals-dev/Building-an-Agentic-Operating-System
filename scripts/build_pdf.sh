#!/usr/bin/env bash
# Usage: scripts/build_pdf.sh  -> build/interior.pdf (6x9 in, KDP paperback interior)
set -euo pipefail; cd "$(dirname "$0")/.."
python3 scripts/prep_print.py
pandoc build/book-body.md -f markdown+smart -o build/interior.pdf --pdf-engine=xelatex \
  --top-level-division=part --no-highlight -V linkcolor=black -V toccolor=black -V urlcolor=black \
  -V documentclass=book -V classoption=openright -V fontsize=11pt -V linestretch=1.08 \
  -V geometry:paperwidth=6in -V geometry:paperheight=9in -V geometry:inner=0.8in -V geometry:outer=0.55in -V geometry:top=0.7in -V geometry:bottom=0.8in \
  -V mainfont="Crimson Text" -V sansfont="Inter" -V monofont="DejaVu Sans Mono" -V monofontoptions="Scale=0.78" \
  \
  -H build/print-header.tex -B build/titlepages.tex \
  -M title="" 2>build/pdf-warnings.txt || { tail -30 build/pdf-warnings.txt; exit 1; }
pdfinfo build/interior.pdf | grep -E "Pages|Page size"
