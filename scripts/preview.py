#!/usr/bin/env python3
"""Hojas de miniaturas + cobertura de tinta de un PDF.

Uso: python3 preview.py documento.pdf [carpeta_salida] [--ink-limit 0.12]
Crea hojas de 8 páginas (sheet_00.png, ...) para revisar el diseño con la
herramienta de ver imágenes, y avisa de las páginas con demasiada tinta
(útil para la versión de impresión B/N).
"""
import sys, glob, os, subprocess, pathlib
from PIL import Image
import numpy as np

pdf = sys.argv[1]
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "preview")
limit = float(sys.argv[sys.argv.index("--ink-limit") + 1]) if "--ink-limit" in sys.argv else 0.12
out.mkdir(exist_ok=True)
for f in out.glob("pg-*.png"):
    f.unlink()
subprocess.run(["pdftoppm", "-png", "-r", "55", pdf, str(out / "pg")], check=True)
fs = sorted(out.glob("pg-*.png"))
ims = [Image.open(f) for f in fs]
w, h = ims[0].size
for k in range(0, len(ims), 8):
    chunk = ims[k:k + 8]
    S = Image.new("RGB", (w * 4, h * ((len(chunk) + 3) // 4)), "white")
    for i, im in enumerate(chunk):
        S.paste(im, ((i % 4) * w, (i // 4) * h))
    S.save(out / f"sheet_{k // 8:02d}.png")
cov = [1 - np.asarray(im.convert("L"), dtype=float).mean() / 255 for im in ims]
print(f"{len(ims)} páginas · tinta media {np.mean(cov):.1%} · máx {max(cov):.1%}")
heavy = [i + 1 for i, c in enumerate(cov) if c > limit]
print("Páginas por encima del límite:", heavy if heavy else "ninguna")
