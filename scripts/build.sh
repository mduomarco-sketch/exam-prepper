#!/usr/bin/env bash
# Compila con XeLaTeX (2 pasadas para índice) y resume errores y desbordes.
# Uso: bash build.sh archivo.tex
set -u
f="${1%.tex}"
xelatex -interaction=nonstopmode "$f.tex" > /dev/null 2>&1
xelatex -interaction=nonstopmode "$f.tex" > /dev/null 2>&1
errs=$(grep -c "^!" "$f.log" || true)
over=$(grep -c "Overfull" "$f.log" || true)
pages=$(pdfinfo "$f.pdf" 2>/dev/null | awk '/Pages/{print $2}')
echo "Errores: $errs · Overfull: $over · Páginas: ${pages:-?}"
[ "$errs" != "0" ] && grep -n -A4 "^!" "$f.log" | head -30
[ "$over" != "0" ] && grep -A2 "Overfull" "$f.log" | head -15
exit 0
