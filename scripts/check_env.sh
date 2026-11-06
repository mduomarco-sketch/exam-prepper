#!/usr/bin/env bash
# Comprueba el entorno para ExamPrepper e intenta instalar lo que falte.
ok(){ printf "  \033[32m✔\033[0m %s\n" "$1"; }; ko(){ printf "  \033[31m✘\033[0m %s\n" "$1"; }
echo "ExamPrepper · comprobación de entorno"
command -v xelatex >/dev/null && ok "xelatex" || ko "xelatex (instala texlive-xetex)"
for p in tcolorbox.sty pgfplots.sty titlesec.sty polyglossia.sty unicode-math.sty; do
  kpsewhich $p >/dev/null && ok "$p" || ko "$p (instala texlive-latex-extra / texlive-pictures)"; done
if kpsewhich hyph-es.tex >/dev/null; then ok "guionización española"; else
  ko "guionización española: intentando instalar texlive-lang-spanish"
  (apt-get install -y -q texlive-lang-spanish >/dev/null 2>&1 || sudo apt-get install -y -q texlive-lang-spanish >/dev/null 2>&1) && ok "instalada" || ko "no se pudo instalar (el PDF compila igual, con más desbordes)"; fi
fc-list | grep -qi poppins && ok "fuente Poppins" || ko "Poppins no está (se usará Latin Modern Sans)"
fc-list | grep -qi "DejaVu Sans" && ok "fuente DejaVu Sans (símbolos)" || ko "DejaVu Sans no está (símbolos con Latin Modern)"
command -v pdftoppm >/dev/null && ok "pdftoppm (previsualización)" || ko "pdftoppm (instala poppler-utils)"
python3 -c "import sympy" 2>/dev/null && ok "sympy (verificación de soluciones)" || { ko "sympy: instalando"; pip install sympy --break-system-packages -q 2>/dev/null || pip install sympy -q; }
python3 -c "import PIL, numpy" 2>/dev/null && ok "Pillow + numpy" || { ko "Pillow/numpy: instalando"; pip install pillow numpy --break-system-packages -q 2>/dev/null || pip install pillow numpy -q; }
