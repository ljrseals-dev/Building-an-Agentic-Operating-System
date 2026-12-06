#!/usr/bin/env bash
# Rebuild every publishing artifact. Needs: python3, pandoc, xelatex, rsvg-convert, poppler-utils, ImageMagick.
set -euo pipefail; cd "$(dirname "$0")/.."
python3 scripts/assemble_manuscript.py
scripts/build_pdf.sh
python3 - <<'PY'
import pathlib,re
t=pathlib.Path("build/book-body.md").read_text()
t=re.sub(r"```\{=latex\}.*?```\n?","",t,flags=re.S).replace("{-  .unlisted}","{-}")
t=re.sub(r'!\[\]\((.*?)\)\{width=100% fig-alt="(.*?)"\}', r'<img src="\1" alt="\2" style="width:100%"/>', t)
pathlib.Path("build/book-ebook.md").write_text(t)
PY
python3 scripts/build_cover.py white
pandoc build/meta.yaml build/book-ebook.md -f markdown+smart -o build/ebook.epub --epub-cover-image=cover/cover.png --css=build/epub.css --toc --toc-depth=2 --split-level=2 --top-level-division=part
pandoc build/meta.yaml build/book-ebook.md -f markdown+smart -o build/manuscript.docx --toc --toc-depth=2
mkdir -p kdp
cp build/interior.pdf kdp/paperback-interior-6x9.pdf; cp build/ebook.epub kdp/ebook.epub; cp build/manuscript.docx kdp/manuscript.docx
cp cover/cover.png kdp/ebook-cover-1600x2560.png; cp cover/cover-print-wrap.pdf kdp/paperback-cover-wrap.pdf; cp cover/cover-print-wrap.png kdp/paperback-cover-wrap.png
echo built
