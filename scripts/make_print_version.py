#!/usr/bin/env python3
"""Genera la versión de impresión B/N de un dossier ExamPrepper.

Uso: python3 make_print_version.py <carpeta_color> <carpeta_salida>

- Copia los .tex de <carpeta_color> a <carpeta_salida> (omite preambulo*.tex y hojas*.tex:
  las hojas ya usan el preámbulo B/N y se compilan aparte).
- Sustituye \\input{preambulo_color} por \\input{preambulo_bn} y copia de la skill
  assets/preambulo_bn.tex y scripts/build.sh.
- Convierte rellenos de color en grises claros con borde, texto blanco en negro,
  cabeceras de tabla oscuras en gris claro y barras de gráficos en grises/tramas.
- Al final AVISA de los rellenos sólidos que no ha sabido convertir (en B/N, navy/teal/…
  son grises oscuros: un relleno sólido sin «!N» gasta mucho tóner). Revísalos a mano.
No toca la carpeta original.
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

import re, sys, shutil, pathlib

COL = r"(?:navy|teal|coral|amber|morado|verde|azul|gris)"
END = r"(?=[,\]}\s])"          # color sólido: sin «!N» ni más letras detrás

def bn(s: str) -> str:
    s = s.replace("text=white", "text=black").replace(r"\color{white}", r"\color{black}")
    s = s.replace("coltitle=white", "coltitle=black").replace("coltext=white", "coltext=black")
    s = re.sub(rf"colbacktitle\s*=\s*{COL}{END}", "colbacktitle=black!10", s)
    s = re.sub(rf"colback\s*=\s*{COL}{END}", "colback=black!4,colframe=black,boxrule=0.8pt", s)
    s = re.sub(rf"\\(rowcolor|cellcolor|columncolor)(\[[^\]]*\])?\{{{COL}\}}", r"\\\1{black!12}", s)
    s = s.replace(r"\tikz\node[fill=#1,text=", r"\tikz\node[draw=black,line width=0.8pt,fill=white,text=")
    # barras de gráficos: tonos distintos y una trama
    fills = iter(["fill=black!55,draw=black", "fill=black!20,draw=black",
                  "fill=white,draw=black,postaction={pattern=north east lines}",
                  "fill=black!35,draw=black", "fill=white,draw=black,postaction={pattern=dots}"] * 4)
    s = re.sub(r"\\addplot\s*(\+?)\[fill=[a-z]+(?:!\d+)?,\s*draw=none\]",
               lambda m: r"\addplot" + m.group(1) + "[" + next(fills) + "]", s)
    # resto de rellenos sólidos de color -> gris muy claro con borde
    s = re.sub(rf"fill\s*=\s*{COL}{END}", "fill=black!7,draw=black!75", s)
    return s

def pendientes(s: str):
    """Rellenos sólidos de color que siguen ahí tras la conversión."""
    pat = re.compile(rf"(?:fill|colback|colbacktitle|rowcolor|cellcolor|pagecolor)\s*[={{]\s*{COL}(?![!\w])")
    return [(s.count("\n", 0, m.start()) + 1, m.group(0)) for m in pat.finditer(s)]

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    src, dst = map(pathlib.Path, sys.argv[1:3])
    if src.resolve() == dst.resolve():
        print("ERROR: la carpeta de salida no puede ser la de color"); sys.exit(1)
    dst.mkdir(parents=True, exist_ok=True)
    skill = pathlib.Path(__file__).resolve().parent.parent
    shutil.copy(skill / "assets" / "preambulo_bn.tex", dst / "preambulo_bn.tex")
    shutil.copy(skill / "scripts" / "build.sh", dst / "build.sh")
    avisos = []
    for f in sorted(src.glob("*.tex")):
        if f.name.startswith(("preambulo", "hojas")):
            continue
        s = bn(f.read_text(encoding="utf-8").replace(r"\input{preambulo_color}", r"\input{preambulo_bn}"))
        (dst / f.name).write_text(s, encoding="utf-8")
        avisos += [(f.name, ln, txt) for ln, txt in pendientes(s)]
    print(f"Versión B/N creada en {dst} (con preambulo_bn.tex y build.sh)")
    if avisos:
        print(f"AVISO: {len(avisos)} relleno(s) sólido(s) de color sin convertir; cámbialos a mano a black!N claro:")
        for name, ln, txt in avisos[:30]:
            print(f"  {name}:{ln}  {txt}")

if __name__ == "__main__":
    main()
