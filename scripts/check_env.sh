#!/usr/bin/env bash
# Comprueba el entorno para ExamPrepper e intenta instalar lo que falte.
# Funciona en Linux (apt) y en Windows con Git Bash (MiKTeX vía winget, PyMuPDF en vez de poppler).
ok(){ printf "  \033[32m✔\033[0m %s\n" "$1"; }; ko(){ printf "  \033[31m✘\033[0m %s\n" "$1"; }
echo "ExamPrepper · comprobación de entorno"
for d in "$HOME/AppData/Local/Programs/MiKTeX/miktex/bin/x64" "/c/Program Files/MiKTeX/miktex/bin/x64"; do
  [ -d "$d" ] && PATH="$d:$PATH"
done
PY=python3; $PY -c "1" 2>/dev/null || PY=python
WIN=0; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) WIN=1;; esac

if command -v xelatex >/dev/null; then ok "xelatex"; else
  if [ $WIN = 1 ]; then
    ko "xelatex: no hay LaTeX. Pide permiso al usuario e instala MiKTeX (≈150 MB, en segundo plano):"
    echo "      winget install --id MiKTeX.MiKTeX -e --silent --accept-package-agreements --accept-source-agreements --scope user"
    echo "      después: initexmf --set-config-value=[MPM]AutoInstall=1  (los paquetes se bajan al compilar)"
  else ko "xelatex (instala texlive-xetex)"; fi
fi
if command -v kpsewhich >/dev/null; then
  for p in tcolorbox.sty pgfplots.sty titlesec.sty polyglossia.sty unicode-math.sty needspace.sty; do
    kpsewhich $p >/dev/null && ok "$p" || ko "$p (texlive-latex-extra / MiKTeX lo instala al compilar)"; done
  # MiKTeX: las fuentes Latin Modern OpenType deben estar en la caché de fontconfig
  if command -v fc-list >/dev/null && ! fc-list 2>/dev/null | grep -qi "latin modern"; then
    ko "Latin Modern no visible para XeTeX: ejecutando fc-cache"; fc-cache -f >/dev/null 2>&1; fi
  if kpsewhich hyph-es.tex >/dev/null; then ok "guionización española"; else
    ko "guionización española: intentando instalar texlive-lang-spanish"
    (apt-get install -y -q texlive-lang-spanish >/dev/null 2>&1 || sudo apt-get install -y -q texlive-lang-spanish >/dev/null 2>&1) && ok "instalada" || ko "no se pudo (en MiKTeX se instala sola; si no, el PDF compila igual)"; fi
fi
if command -v fc-list >/dev/null; then
  fc-list | grep -qi poppins && ok "fuente Poppins" || ko "Poppins no está (se usará Latin Modern Sans)"
  fc-list | grep -qiE "DejaVu Sans|Segoe UI Symbol" && ok "fuente de símbolos (DejaVu Sans / Segoe UI Symbol)" || ko "sin fuente de símbolos (✔ ☐ ★ saldrán vacíos)"
fi
if command -v pdftoppm >/dev/null; then ok "pdftoppm (previsualización)"
elif $PY -c "import pymupdf" 2>/dev/null; then ok "PyMuPDF (previsualización y rasterizado de PDF escaneados)"
else ko "ni pdftoppm ni PyMuPDF: instalando PyMuPDF"; $PY -m pip install pymupdf -q 2>/dev/null; fi
command -v pdftotext >/dev/null && ok "pdftotext (usa siempre -enc UTF-8)" || ko "pdftotext no está (usa PyMuPDF: page.get_text())"
$PY -c "import sympy" 2>/dev/null && ok "sympy (verificación de soluciones)" || { ko "sympy: instalando"; $PY -m pip install sympy --break-system-packages -q 2>/dev/null || $PY -m pip install sympy -q; }
$PY -c "import pint" 2>/dev/null && ok "pint (unidades en verify.py)" || { ko "pint: instalando"; $PY -m pip install pint --break-system-packages -q 2>/dev/null || $PY -m pip install pint -q; }
$PY -c "import PIL, numpy" 2>/dev/null && ok "Pillow + numpy" || { ko "Pillow/numpy: instalando"; $PY -m pip install pillow numpy --break-system-packages -q 2>/dev/null || $PY -m pip install pillow numpy -q; }
