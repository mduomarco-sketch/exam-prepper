#!/usr/bin/env python3
"""
Pruebas automáticas T1–T3 del control de calidad (references/control_calidad.md).

Uso: python qa_checks.py <carpeta_construcción> [--visual] [--main main] [--hojas hojas]
  --visual  asignatura visual (Materiales, Termo, Máquinas…): exige densidad de figuras.
Sale con código 1 si algo falla. No sustituye a las pruebas T4–T8 (revisores y revisión visual).
"""
import sys, re, os, glob, subprocess

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opts = sys.argv[1:]
d = args[0] if args else "."
visual = "--visual" in opts
def opt(name, default):
    return opts[opts.index(name) + 1] if name in opts and opts.index(name) + 1 < len(opts) else default
MAIN, HOJAS = opt("--main", "main"), opt("--hojas", "hojas")
fails, warns = [], []
def rd(p):
    return open(p, encoding="utf-8", errors="replace").read()
def strip(tex):
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    tex = re.sub(r"\$\$.*?\$\$|\\\[.*?\\\]|\\begin\{(align|equation|gather)\*?\}.*?\\end\{\1\*?\}", " ", tex, flags=re.S)
    return tex

# ---------- T1 números
vp = os.path.join(d, "verify.py")
if os.path.exists(vp):
    r = subprocess.run([sys.executable, "verify.py"], cwd=d, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + (r.stderr or "")
    if "FALLOS: 0" not in out:
        fails.append("T1 verify.py no termina en «FALLOS: 0»")
else:
    fails.append("T1 no existe verify.py")

# ---------- T2 compilación
for name in (MAIN, HOJAS):
    lp = os.path.join(d, name + ".log")
    if not os.path.exists(lp):
        fails.append(f"T2 falta {name}.log (¿no se ha compilado?)"); continue
    log = rd(lp)
    for pat, label in ((r"^!", "errores"), (r"Overfull", "overfull"), (r"Missing character", "caracteres que faltan")):
        n = len(re.findall(pat, log, re.M))
        if n: fails.append(f"T2 {name}: {n} {label}")
    # nada partido entre páginas: check_breaks.py (junto a este script o en la carpeta de construcción)
    pdfp = os.path.join(d, name + ".pdf")
    cb = next((c for c in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_breaks.py"),
                           os.path.join(d, "check_breaks.py")) if os.path.exists(c)), None)
    if os.path.exists(pdfp) and cb:
        r = subprocess.run([sys.executable, cb, pdfp], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if "CORTES: OK" not in (r.stdout or ""):
            fails.append(f"T2 {name}: check_breaks no da «CORTES: OK» (títulos huérfanos; ejecútalo para ver dónde)")
    elif os.path.exists(pdfp):
        warns.append("T2 no encuentro check_breaks.py: cópialo a la carpeta de construcción")

# ---------- archivos
main_tex = os.path.join(d, MAIN + ".tex")
teoria = []
if os.path.exists(main_tex):
    for f in re.findall(r"\\(?:input|include)\{([^}]+)\}", rd(main_tex)):
        p = os.path.join(d, f if f.endswith(".tex") else f + ".tex")
        if os.path.exists(p) and "preambulo" not in f:
            teoria.append(p)
else:
    fails.append(f"T3 falta {MAIN}.tex")
hojas_tex = os.path.join(d, HOJAS + ".tex")
hojas = rd(hojas_tex) if os.path.exists(hojas_tex) else ""
if not hojas: fails.append(f"T3 falta {HOJAS}.tex")

# ---------- T3a cada hoja con sus respuestas
dias = re.split(r"(?=\\hojadia\{)", re.sub(r"(?<!\\)%.*", "", hojas))[1:]  # sin comentarios: la plantilla cita \hojadia{n}… en uno
for i, blk in enumerate(dias, 1):
    if "\\respuestas{" not in blk:
        fails.append(f"T3a hoja del día {i}: sin bloque \\respuestas")
if hojas and not dias: fails.append("T3a no se encuentra ninguna \\hojadia")

# ---------- T3b sin ejercicios encadenados entre días
DEP = r"(del d[ií]a anterior|de ayer|hoja anterior|resultado (obtenido )?(del|en el) (d[ií]a|ejercicio) |obtenid[oa]s? (ayer|en la hoja|el d[ií]a)|usa (el|los) (resultado|datos?) de(l)? (E|ejercicio |d[ií]a )|contin[uú]a el ejercicio)"
for m in re.finditer(DEP, strip(hojas), re.I):
    ctx = strip(hojas)[max(0, m.start() - 50): m.end() + 40].replace("\n", " ")
    fails.append(f"T3b posible ejercicio encadenado: «…{ctx}…»")

# ---------- T3c/d/f/g sobre la teoría
NO_TEORIA = r"(banco|soluci|simulacro|formulario|errat|demostraci|errores|radiograf|plan de estudio|c[oó]mo usar|antes de empezar|mapa de la asignatura|procedimientos que tienes)"
fig_n, words_n = 0, 0
for p in teoria:
    s = strip(rd(p)); base = os.path.basename(p)
    fig_n += len(re.findall(r"\\includegraphics|\\begin\{tikzpicture\}|\\anotada|\\dosfig|\\begin\{axis\}", s))
    for para in re.split(r"\n\s*\n", s):
        if re.search(r"\\begin\{(tabular|tabularx|longtable|tikzpicture|enumerate|itemize)", para): continue
        txt = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?|[{}]", " ", para)
        n = len(re.findall(r"\w+", re.sub(r"\$[^$]*\$", " X ", txt)))
        if n > 110:
            fails.append(f"T3c {base}: párrafo de {n} palabras («{' '.join(txt.split()[:8])}…»)")
        for im in re.findall(r"(?<!\$)\$([^$]+)\$(?!\$)", para):
            if im.count("=") > 3:
                fails.append(f"T3d {base}: fórmulas encadenadas en línea («${im[:60]}…$»)")
    for sec in re.split(r"(?=\\section\{)", s)[1:]:
        title = re.match(r"\\section\{([^}]*)", sec).group(1)
        if re.search(NO_TEORIA, title, re.I): continue
        prose = len(re.findall(r"\w+", re.sub(r"\\[a-zA-Z]+|\$[^$]*\$", " ", sec)))
        words_n += prose
        if prose > 250 and "\\begin{ahoratu}" not in sec:
            fails.append(f"T3f {base}: sección «{title[:50]}» sin «Ahora tú»")
        if re.search(r"\\begin\{examen\}", sec):
            for ex in re.findall(r"\\begin\{examen\}.*?\\end\{examen\}", sec, re.S):
                if len(re.findall(r"(?<!\$)\$[^$]+\$(?!\$)", ex)) > 25 and "enumerate" not in ex:
                    warns.append(f"T3d {base}: caja «examen» con muchas fórmulas en línea y sin pasos numerados («{title[:40]}»)")
FRANJAS = r"\((ma[ñn]ana|tarde|noche)\)|\b(Ma[ñn]ana|Tarde|Noche)\s*:|& *(Ma[ñn]ana|Tarde|Noche) *&"
for p, s in [(x, strip(rd(x))) for x in teoria] + [(hojas_tex, strip(hojas))]:
    n = len(re.findall(FRANJAS, s))
    if n: fails.append(f"T3g {os.path.basename(p)}: {n} franjas mañana/tarde/noche (usa lista de tareas con tiempos y ★)")

# ---------- T3e densidad visual
if visual and words_n:
    pages_teoria = words_n / 420.0
    need = pages_teoria / 1.5
    if fig_n < need:
        fails.append(f"T3e pocas figuras: {fig_n} para ≈{pages_teoria:.0f} págs. de teoría (mínimo {need:.0f})")

# ---------- T3h extensión
pdf = os.path.join(d, MAIN + ".pdf")
if os.path.exists(pdf):
    n = None
    try:
        import pymupdf; n = len(pymupdf.open(pdf))
    except Exception:
        try:
            o = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
            n = int(re.search(r"Pages:\s+(\d+)", o).group(1))
        except Exception:
            warns.append("T3h no se ha podido contar las páginas")
    if n and not (30 <= n <= 45):
        warns.append(f"T3h el dossier tiene {n} páginas (objetivo 30–45): justifícalo en QA_INFORME.md o recorta")

for w in warns: print("AVISO  ", w)
for f in fails: print("FALLO  ", f)
print(f"\nfiguras: {fig_n} · palabras de teoría: {words_n} · hojas: {len(dias)}")
print("QA AUTOMÁTICO: OK" if not fails else f"QA AUTOMÁTICO: {len(fails)} FALLOS")
sys.exit(1 if fails else 0)
