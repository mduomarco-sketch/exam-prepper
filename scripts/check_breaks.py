#!/usr/bin/env python3
"""Comprueba en el PDF que nada queda «roto» entre páginas.

Uso: python3 check_breaks.py documento.pdf [--min-fill 0.55]

- ERROR  título huérfano: la última línea de texto de una página es un título (sección o
         apartado) y su contenido empieza en la página siguiente.
- AVISO  página medio vacía: el contenido acaba antes del 55 % de la altura y la página
         siguiente NO empieza con un título nuevo (es decir, algo se ha ido a la siguiente
         porque no cabía). Revísala: suele ser una caja demasiado larga que conviene dividir
         en dos cajas lógicas (enunciado / resolución).
Las cajas (tcolorbox) son unbreakable en los preámbulos: no pueden partirse; si una no cabe en
una página, build.sh lo detecta como Overfull \\vbox.
Código de salida: 0 = «CORTES: OK»; 1 = hay títulos huérfanos.
"""
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
import pymupdf

pdf = sys.argv[1]
min_fill = float(sys.argv[sys.argv.index("--min-fill") + 1]) if "--min-fill" in sys.argv else 0.55
HEAD_SIZE = 13.0          # \subsection (Large) ≈ 14,4 pt; \section ≈ 17 pt; cuerpo 10,95 pt

doc = pymupdf.open(pdf)
info = []
for pno, page in enumerate(doc):
    H = page.rect.height
    lines = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            spans = [s for s in l["spans"] if s["text"].strip()]
            if not spans:
                continue
            y0, y1 = l["bbox"][1], l["bbox"][3]
            if y1 < 0.065 * H or y0 > 0.915 * H:      # cabecera y número de página
                continue
            lines.append((y0, y1, max(s["size"] for s in spans), "".join(s["text"] for s in spans).strip()))
    lines.sort()
    info.append((H, lines))

errores, avisos = 0, 0
for pno, (H, lines) in enumerate(info):
    if not lines:
        continue
    last = lines[-1]
    nxt = info[pno + 1][1] if pno + 1 < len(info) else []
    if last[2] >= HEAD_SIZE and len(lines) > 1 and last[0] > 0.6 * H:
        print(f"ERROR  p.{pno+1}: título huérfano al pie: «{last[3][:60]}»")
        errores += 1
    fill = max(l[1] for l in lines) / H
    next_starts_heading = bool(nxt) and nxt[0][2] >= HEAD_SIZE
    big_title_page = any(l[2] >= 30 for l in lines)            # portadas y portadillas
    if fill < min_fill and nxt and not next_starts_heading and not big_title_page:
        print(f"AVISO  p.{pno+1}: página llena solo al {fill:.0%} y la siguiente no empieza con título")
        avisos += 1

print(f"\nTítulos huérfanos: {errores} · Páginas medio vacías: {avisos}")
print("CORTES: OK" if errores == 0 else "CORTES: FALLA")
sys.exit(1 if errores else 0)
