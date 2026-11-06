#!/usr/bin/env python3
"""
Revisión página a página: renderiza el PDF en pares de páginas legibles.

Uso: python3 review_pages.py documento.pdf carpeta_salida [dpi=85]
Crea p01.png (págs. 1–2), p03.png (págs. 3–4)... a ~85 dpi, que se leen bien
con la herramienta de ver imágenes. Las miniaturas de preview.py (55 dpi) solo
sirven para ver la forma general: para comprobar contenido, fórmulas, títulos
huérfanos y solapes hay que mirar ESTOS pares, todos, antes de entregar.
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

import sys, pathlib
from PIL import Image

pdf, out = sys.argv[1], pathlib.Path(sys.argv[2])
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 85
out.mkdir(parents=True, exist_ok=True)
for f in out.glob("p*.png"):
    f.unlink()
try:
    import pymupdf
    ims = []
    for p in pymupdf.open(pdf):
        px = p.get_pixmap(dpi=dpi)
        ims.append(Image.frombytes("RGB", (px.width, px.height), px.samples))
except ImportError:
    import subprocess
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), pdf, str(out / "raw")], check=True)
    ims = [Image.open(f) for f in sorted(out.glob("raw-*.png"))]
w, h = ims[0].size
for k in range(0, len(ims), 2):
    S = Image.new("RGB", (w * 2 + 10, h), "gray")
    for i, im in enumerate(ims[k:k + 2]):
        S.paste(im, (i * (w + 10), 0))
    S.save(out / f"p{k + 1:02d}.png")
for f in out.glob("raw-*.png"):
    f.unlink()
print(f"{len(ims)} páginas → {(len(ims) + 1) // 2} imágenes en {out}")
