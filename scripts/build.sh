#!/usr/bin/env bash
# Compila con XeLaTeX (3 pasadas: índice + posiciones de tikz "remember picture";
# sin la 3.ª las portadillas pueden salir EN BLANCO) y resume errores, desbordes,
# glifos que faltan y nº de páginas.
# Uso: bash build.sh archivo.tex
set -u
# MiKTeX en Windows (instalación por usuario con winget) no siempre está en el PATH
for d in "$HOME/AppData/Local/Programs/MiKTeX/miktex/bin/x64" "/c/Program Files/MiKTeX/miktex/bin/x64"; do
  [ -d "$d" ] && PATH="$d:$PATH"
done
f="${1%.tex}"
for i in 1 2 3; do xelatex -interaction=nonstopmode "$f.tex" > /dev/null 2>&1; done
errs=$(grep -c "^!" "$f.log" || true)
over=$(grep -c "Overfull" "$f.log" || true)
pages=$(pdfinfo "$f.pdf" 2>/dev/null | awk '/Pages/{print $2}')
if [ -z "$pages" ]; then
  for py in python3 python; do
    pages=$($py -c "import pymupdf,sys;print(len(pymupdf.open(sys.argv[1])))" "$f.pdf" 2>/dev/null) && [ -n "$pages" ] && break
  done
fi
echo "Errores: $errs · Overfull: $over · Páginas: ${pages:-?}"
[ "$errs" != "0" ] && grep -n -A4 "^!" "$f.log" | head -30
[ "$over" != "0" ] && grep -A2 "Overfull" "$f.log" | head -30
# Glifos que la fuente no tiene (↔ ★ ≈ ☐, μ en negrita…): desaparecen en silencio del PDF
grep "Missing character" "$f.log" | sort | uniq -c | head
exit 0
