#!/usr/bin/env python3
"""
Genera hojas.tex a partir de hojas_src.tex copiando los enunciados del dossier.

Uso: python3 make_hojas.py <tex_banco> [hojas_src.tex] [hojas.tex] [más .tex...]
  <tex_banco>: el .tex del dossier que contiene el banco de ejercicios
               (cajas \\begin{ejer}{E1 · ...}, preguntas \\tq{...} y la lista PQ).
En hojas_src.tex, estas líneas se sustituyen:
  %%E 1 2 3      -> cajas E1, E2, E3 copiadas literalmente
  %%T 1-8        -> preguntas de test T1–T8 en 2 columnas (numeración conservada)
  %%PQ 1-4       -> preguntas de prácticas PQ1–PQ4 con línea para responder
  %%L 3 4        -> tarjetas de lectura de gráficas \\lect{L3 · ...} (pasa su .tex como argumento extra)
Además añade \\Needspace antes de cada \\subsection* para que ningún título de
apartado («D · Test del día») quede huérfano al pie de página.
Así el plan, el dossier y las hojas mantienen la misma numeración sin copiar a mano.
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

import re, sys

banco = sys.argv[1]
src = sys.argv[2] if len(sys.argv) > 2 else "hojas_src.tex"
dst = sys.argv[3] if len(sys.argv) > 3 else "hojas.tex"
extra = sys.argv[4:]  # más .tex del dossier donde buscar (p.ej. el de lecturas de gráficas)

p5 = "\n".join(open(f, encoding="utf-8").read() for f in [banco] + extra)
# Lecturas de gráficas: líneas \lect{L3 · ...}{G7}{figs/...}{pregunta}  ->  %%L 3 4
lects = {int(m.group(1)): m.group(0) for m in re.finditer(r"^\\lect\{L(\d+) .*$", p5, re.M)}
ejer = {int(m.group(1)): m.group(0)
        for m in re.finditer(r"\\begin\{ejer\}\{E(\d+) .*?\\end\{ejer\}", p5, re.S)}
tests = re.findall(r"^\\tq\{.*$", p5, re.M)
m = re.search(r"PQ\\arabic\*\.\}.*?\n(.*?)\\end\{enumerate\}", p5, re.S)
pqs = re.findall(r"^\\item .*$", m.group(1), re.M) if m else []
print(f"Encontrados: {len(ejer)} ejercicios, {len(tests)} test, {len(pqs)} PQ, {len(lects)} lecturas")

out = []
for line in open(src, encoding="utf-8").read().splitlines():
    if line.startswith("%%E "):
        out += [ejer[int(n)] for n in line.split()[1:]]
    elif line.startswith("%%T "):
        a, b = map(int, line.split()[1].split("-"))
        out.append(r"\begin{multicols}{2}\raggedcolumns\small\begin{enumerate}[label={\sffamily\bfseries T\arabic*.},start=%d,leftmargin=2.4em,itemsep=4pt]" % a)
        out += tests[a - 1:b]
        out.append(r"\end{enumerate}\end{multicols}")
    elif line.startswith("%%L "):
        out += [lects[int(n)] for n in line.split()[1:]]
    elif line.startswith("%%PQ "):
        a, b = map(int, line.split()[1].split("-"))
        out.append(r"\begin{enumerate}[label={\sffamily\bfseries PQ\arabic*.},start=%d,leftmargin=2.8em,itemsep=6pt]\small" % a)
        out += [q + r"\par\vspace{2pt}\rule{\linewidth}{0.3pt}" for q in pqs[a - 1:b]]
        out.append(r"\end{enumerate}")
    else:
        out.append(line)
out = [r"\Needspace{12\baselineskip}" + l if l.startswith(r"\subsection*{") else l for l in out]
open(dst, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("Generado", dst)
