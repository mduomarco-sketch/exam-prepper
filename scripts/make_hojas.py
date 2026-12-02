#!/usr/bin/env python3
"""
Genera hojas.tex a partir de hojas_src.tex copiando los enunciados del dossier.

Uso: python3 make_hojas.py <tex_banco>[,<otro.tex>...] [hojas_src.tex] [hojas.tex]
  <tex_banco>: el .tex (o varios, separados por comas, en orden) del dossier que contiene
               el banco: cajas \\begin{ejer}{E1 · ...}, preguntas \\tq{...} (una por línea)
               y la lista de prácticas con label PQ\\arabic*.
En hojas_src.tex, estas líneas se sustituyen:
  %%E 1 2 3      -> cajas E1, E2, E3 copiadas literalmente
  %%T 1-8        -> preguntas de test T1–T8 en 2 columnas (numeración conservada)
  %%PQ 1-4       -> preguntas de prácticas PQ1–PQ4 con línea para responder
  %%L 3 4        -> tarjetas de lectura de gráficas \\lect{L3 · ...} (una por línea; si están en
                    otro .tex, pásalo también en el primer argumento, separado por comas)
Las respuestas NO se copian: cada día acaba en \\respuestas{n}{…}, escrito a mano desde verify.py.
Además añade \\Needspace antes de cada \\subsection* para que ningún título de
apartado («D · Test del día») quede huérfano al pie de página.
Si una referencia no existe en el banco, se detiene con un mensaje claro (código 1).
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

import re, sys

def die(msg):
    print("ERROR:", msg)
    sys.exit(1)

def rango(tok, linea):
    """'1-8' -> (1, 8); '5' -> (5, 5)."""
    m = re.fullmatch(r"(\d+)(?:-(\d+))?", tok)
    if not m:
        die(f"rango mal escrito «{tok}» en la línea: {linea}")
    a = int(m.group(1)); b = int(m.group(2) or a)
    if b < a:
        die(f"rango al revés «{tok}» en la línea: {linea}")
    return a, b

def balanced(s):
    """True si las llaves no escapadas están equilibradas."""
    d = 0
    for i, c in enumerate(s):
        if c in "{}" and (i == 0 or s[i - 1] != "\\"):
            d += 1 if c == "{" else -1
    return d == 0

if len(sys.argv) < 2:
    die(__doc__)
bancos = sys.argv[1].split(",")
src = sys.argv[2] if len(sys.argv) > 2 else "hojas_src.tex"
dst = sys.argv[3] if len(sys.argv) > 3 else "hojas.tex"

try:
    p5 = "\n".join(open(b, encoding="utf-8").read() for b in bancos)
    src_lines = open(src, encoding="utf-8").read().splitlines()
except FileNotFoundError as e:
    die(f"no encuentro {e.filename}")

ejer = {}
for m in re.finditer(r"\\begin\{ejer\}\{\s*E(\d+)\b.*?\\end\{ejer\}", p5, re.S):
    n = int(m.group(1))
    if n in ejer:
        die(f"E{n} aparece dos veces en el banco")
    ejer[n] = m.group(0)

tests = [l.strip() for l in re.findall(r"^[ \t]*\\tq\{.*$", p5, re.M)]
for i, t in enumerate(tests, 1):
    if not balanced(t):
        die(f"T{i} no cierra sus llaves en la misma línea; escribe cada \\tq{{…}}{{a}}{{b}}{{c}}{{d}} en UNA línea:\n  {t[:90]}…")

m = re.search(r"PQ\\arabic\*\.?\}.*?\n(.*?)\\end\{enumerate\}", p5, re.S)
pqs = re.findall(r"^[ \t]*\\item .*$", m.group(1), re.M) if m else []
lects = {}
for m in re.finditer(r"^[ \t]*\\lect\{\s*L(\d+)\b.*$", p5, re.M):
    n = int(m.group(1))
    if n in lects:
        die(f"L{n} aparece dos veces en el banco")
    if not balanced(m.group(0)):
        die(f"L{n} no cierra sus llaves en la misma línea; escribe cada \\lect{{…}}{{G#}}{{figura}}{{pregunta}} en UNA línea")
    lects[n] = m.group(0).strip()
print(f"Encontrados: {len(ejer)} ejercicios, {len(tests)} test, {len(pqs)} PQ, {len(lects)} lecturas")

out = []
for ln, line in enumerate(src_lines, 1):
    where = f"{src}:{ln}"
    if line.startswith("%%E "):
        nums = line.split()[1:]
        for tok in nums:
            a, b = rango(tok, where)
            for n in range(a, b + 1):
                if n not in ejer:
                    die(f"{where} pide E{n}, pero el banco solo tiene E{sorted(ejer)}")
                out.append(ejer[n])
    elif line.startswith("%%T "):
        a, b = rango(line.split()[1], where)
        if b > len(tests):
            die(f"{where} pide T{a}-T{b}, pero el banco solo tiene {len(tests)} preguntas \\tq")
        out.append(r"\begin{multicols}{2}\raggedcolumns\small\begin{enumerate}[label={\sffamily\bfseries T\arabic*.},start=%d,leftmargin=2.4em,itemsep=4pt]" % a)
        out += tests[a - 1:b]
        out.append(r"\end{enumerate}\end{multicols}")
    elif line.startswith("%%PQ "):
        a, b = rango(line.split()[1], where)
        if b > len(pqs):
            die(f"{where} pide PQ{a}-PQ{b}, pero el banco solo tiene {len(pqs)} PQ "
                r"(¿falta la lista enumerate con label PQ\arabic*.?)")
        out.append(r"\begin{enumerate}[label={\sffamily\bfseries PQ\arabic*.},start=%d,leftmargin=2.8em,itemsep=6pt]\small" % a)
        out += [q.strip() + r"\par\vspace{2pt}\rule{\linewidth}{0.3pt}" for q in pqs[a - 1:b]]
        out.append(r"\end{enumerate}")
    elif line.startswith("%%L "):
        for tok in line.split()[1:]:
            a, b = rango(tok, where)
            for n in range(a, b + 1):
                if n not in lects:
                    die(f"{where} pide L{n}, pero el banco solo tiene L{sorted(lects)} "
                        "(¿pasaste el .tex de las lecturas en el primer argumento?)")
                out.append(lects[n])
    else:
        out.append(line)
out = [r"\Needspace{12\baselineskip}" + l if l.startswith(r"\subsection*{") else l for l in out]
open(dst, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("Generado", dst)
