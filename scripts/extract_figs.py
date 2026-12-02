#!/usr/bin/env python3
"""
Extrae las figuras (gráficas, diagramas, tablas escaneadas) de los PDF del material
y monta hojas de contacto etiquetadas para identificarlas de un vistazo.

Uso: python3 extract_figs.py <carpeta_salida> archivo1.pdf [archivo2.pdf ...]
  - Guarda cada imagen única que aparece en la página (≥ 250×150 px) como
    <pdf>_p<página>_x<xref>.png. Las imágenes repetidas en todas las páginas
    (logos, fondos) se guardan una sola vez.
  - Crea contactN.png (16 figuras por hoja, con el nombre en rojo) en la carpeta padre.
Para PDF escaneados (exámenes resueltos) no hay figuras sueltas: rasteriza la página
a 150 dpi con PyMuPDF (page.get_pixmap(dpi=150)) y recorta a mano.
Después: elige las figuras útiles y cópialas a <build>/figs/ con nombres descriptivos
(ex_* = examen real, b_* = boletín, *_leida = con la lectura oficial dibujada).
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

import sys, pathlib
import pymupdf
from PIL import Image, ImageDraw

out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
for f in out.glob("*.png"):
    f.unlink()
for pdf in sys.argv[2:]:
    d = pymupdf.open(pdf)
    tag = pathlib.Path(pdf).stem.replace("_-_", "").replace("Problemas", "P")[:12]
    seen = set()
    for i, p in enumerate(d):
        for im in p.get_images(full=True):
            x = im[0]
            if x in seen or not p.get_image_rects(x):
                continue
            seen.add(x)
            pix = pymupdf.Pixmap(d, x)
            if pix.width < 250 or pix.height < 150:
                continue
            if pix.n - pix.alpha > 3:
                pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
            if pix.alpha:
                pix = pymupdf.Pixmap(pix, 0)
            pix.save(out / f"{tag}_p{i + 1:02d}_x{x}.png")

fs = sorted(out.glob("*.png"))
C, W, H = 4, 420, 300
for k in range(0, len(fs), 16):
    S = Image.new("RGB", (C * W, 4 * (H + 18)), "white")
    dr = ImageDraw.Draw(S)
    for i, f in enumerate(fs[k:k + 16]):
        im = Image.open(f).convert("RGB")
        im.thumbnail((W - 6, H - 6))
        x, y = (i % C) * W, (i // C) * (H + 18)
        S.paste(im, (x + 3, y + 18))
        dr.text((x + 3, y + 3), f.stem, fill="red")
    S.save(out.parent / f"contact{k // 16}.png")
print(f"{len(fs)} figuras en {out}; hojas de contacto en {out.parent}/contact*.png")
