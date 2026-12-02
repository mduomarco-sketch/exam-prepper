#!/usr/bin/env python3
"""Genera la versión de impresión B/N de un dossier ExamPrepper.

Uso: python3 make_print_version.py <carpeta_color> <carpeta_salida>

- Copia todos los .tex de <carpeta_color> a <carpeta_salida>.
- Sustituye \\input{preambulo_color} por \\input{preambulo_bn} (y copia el preámbulo B/N de assets/).
- Convierte rellenos de color en grises claros con borde, texto blanco en negro,
  cabeceras de tabla oscuras en gris claro y barras de gráficos en grises/tramas.
No toca la carpeta original.
"""
import re, sys, shutil, pathlib

def bn(s: str) -> str:
    s = s.replace("text=white", "text=black").replace(r"\color{white}", r"\color{black}")
    s = s.replace("coltitle=white", "coltitle=black").replace("coltext=white", "coltext=black")
    s = re.sub(r"colbacktitle=(navy|morado|verde|teal|coral|azul|amber)([,}])", r"colbacktitle=black!10\2", s)
    s = re.sub(r"colback=(navy|coral|teal|morado|verde|azul|amber),", "colback=black!4,colframe=black,boxrule=0.8pt,", s)
    s = re.sub(r"\\rowcolor\{(navy|teal|coral|morado|verde|azul)\}", r"\\rowcolor{black!12}", s)
    s = s.replace(r"\tikz\node[fill=#1,text=", r"\tikz\node[draw=black,line width=0.8pt,fill=white,text=")
    # barras de gráficos: tonos distintos y una trama
    fills = iter(["fill=black!55,draw=black", "fill=black!20,draw=black",
                  "fill=white,draw=black,postaction={pattern=north east lines}",
                  "fill=black!35,draw=black", "fill=white,draw=black,postaction={pattern=dots}"] * 4)
    s = re.sub(r"\\addplot\[fill=[a-z]+(?:!\d+)?,draw=none\]", lambda m: r"\addplot[" + next(fills) + "]", s)
    # resto de rellenos sólidos de color -> gris muy claro con borde
    s = re.sub(r"fill=(teal|navy|coral|amber|morado|verde|azul|gris)(?![!\w])", "fill=black!7,draw=black!75", s)
    return s

def main():
    src, dst = map(pathlib.Path, sys.argv[1:3])
    dst.mkdir(parents=True, exist_ok=True)
    here = pathlib.Path(__file__).resolve().parent.parent / "assets"
    shutil.copy(here / "preambulo_bn.tex", dst / "preambulo_bn.tex")
    for f in src.glob("*.tex"):
        if f.name.startswith("preambulo"):
            continue
        s = f.read_text(encoding="utf-8")
        s = s.replace(r"\input{preambulo_color}", r"\input{preambulo_bn}")
        (dst / f.name).write_text(bn(s), encoding="utf-8")
    print(f"Versión B/N creada en {dst}")

if __name__ == "__main__":
    main()
