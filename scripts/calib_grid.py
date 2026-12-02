#!/usr/bin/env python3
"""
Superpone una rejilla de referencia (cada 5 % del ancho y del alto) sobre una figura,
para calibrar sus ejes antes de dibujar lecturas encima con \\anotada.

Uso: python3 calib_grid.py figura.png [salida.png]
Mira la imagen resultante y anota, en píxeles o en fracción, dónde caen dos marcas
de cada eje. Con eso:
  - eje lineal:  px(v) = px1 + (v - v1) * (px2 - px1) / (v2 - v1)
  - eje log:     px(v) = px1 + (log10 v - log10 v1) * (px2 - px1) / (log10 v2 - log10 v1)
Coordenadas para \\anotada (origen abajo-izquierda): (px / ancho, 1 - py / alto).
Comprueba después la lectura ampliando la zona (≥ 150 dpi): un desfase de 1 mm
en la figura puede ser un 20 % de error en un eje log.
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import sys
from PIL import Image, ImageDraw

src = sys.argv[1]
dst = sys.argv[2] if len(sys.argv) > 2 else src.rsplit(".", 1)[0] + "_grid.png"
im = Image.open(src).convert("RGB")
W, H = im.size
d = ImageDraw.Draw(im)
for i in range(21):
    x, y = int(W * i / 20), int(H * i / 20)
    c = (255, 0, 0) if i % 2 == 0 else (255, 170, 170)
    d.line([(x, 0), (x, H)], fill=c, width=1)
    d.line([(0, y), (W, y)], fill=c, width=1)
    if i % 2 == 0:
        d.text((x + 2, 2), str(i * 5), fill=(0, 0, 255))
        d.text((2, y + 2), str(i * 5), fill=(0, 0, 255))
im.save(dst)
print(f"{W}x{H} px → {dst}")
