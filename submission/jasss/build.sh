#!/bin/sh
# Rebuild the JASSS submission from the canonical paper (run from submission/jasss).
#   main.pdf       anonymised review copy (upload this)
#   main_full.pdf  same text with author, affiliation and repository link (for checking)
#   figures.zip    the four figures as PNG (800 px wide)
set -e
cp ../../paper/numbers.tex .
python3 tools/make_jasss.py ../../paper/main.tex main.tex
python3 tools/refs_to_bib.py main.tex ../../paper/refs/refs_all.json references.bib
if [ "$(uname)" = Darwin ]; then
  for f in abm_fronts abm_map abm_multi verification; do
    swift tools/pdf2png.swift ../../paper/figures/$f.pdf figures/$f.png 800
  done
fi
tectonic -X compile main.tex
sed 's/\\reviewcopy{true}/\\reviewcopy{false}/' main.tex > main_full.tex
tectonic -X compile main_full.tex
rm main_full.tex
rm -f figures.zip && zip -jq figures.zip figures/*.png
echo built main.pdf main_full.pdf figures.zip
