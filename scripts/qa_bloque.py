#!/usr/bin/env python3
"""Definicion de «bloque terminado» (objetivos D1-D9) de references/workflow_bloques.md.

Uso:  python qa_bloque.py <build_dir> <contrato.json> [--progreso <PROGRESO.txt>]

Contrato (contratos/Bn.json):
{
  "bloque": "B1", "titulo": "Problema 1 (T5)",
  "tex": ["p1.tex"],                 # archivos del bloque (teoria + soluciones)
  "pdf": "main.pdf", "paginas": [7, 18],   # paginas del bloque en el PDF (1-indexado), opcional
  "cobertura": [{"item": "Eksergian con I* variable", "seccion": "sec:eks"}],
  "terminos": ["inercia generalizada", "fuerza generalizada"],
  "ejercicios": ["E1", "E2"],        # IDs marcados en el .tex con \\ejid{E1} y presentes en verify.py
  "escalera": [{"tipo": "P1 I* variable", "resuelto": "R2", "huecos": "X2", "solo": "E3",
                "reservados": ["2021-P1", "2022-P1"]}],
  "figuras": ["fig:yugo", "fig:evolvente"]
}
Sale con codigo 0 solo si D1-D9 pasan. D10 y D11 los cierra un revisor (qa/Bn_D10.md, Bn_D11.md
con una primera linea «VEREDICTO: PASA»).
"""
import json, os, re, subprocess, sys
try:
    sys.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

def strip_comments(t):
    return re.sub(r"(?<!\\)%.*", "", t)

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    build, cpath = sys.argv[1], sys.argv[2]
    prog = sys.argv[sys.argv.index("--progreso") + 1] if "--progreso" in sys.argv else None
    C = json.load(open(cpath, encoding="utf-8"))
    tex = ""
    for f in C["tex"]:
        tex += "\n" + strip_comments(open(os.path.join(build, f), encoding="utf-8").read())
    R = {}  # D -> (ok, detalle)

    # D1 cobertura: cada item con seccion existente (\label) o "no entra: motivo"
    bad = []
    for row in C.get("cobertura", []):
        s = (row.get("seccion") or "").strip()
        if not s:
            bad.append(row["item"] + " (sin seccion)")
        elif not s.lower().startswith("no entra") and ("\\label{%s}" % s) not in tex:
            bad.append(row["item"] + " (label %s no existe)" % s)
    R["D1"] = (not bad and bool(C.get("cobertura")), bad or "ok")

    # D2 terminos definidos con \termino{...}
    defs = [d.lower() for d in re.findall(r"\\termino\{([^}]*)\}", tex)]
    falt = [t for t in C.get("terminos", []) if t.lower() not in defs]
    antes = []
    low = tex.lower()
    for t in C.get("terminos", []):
        i_def = low.find("\\termino{" + t.lower() + "}")
        i_use = low.find(t.lower())
        if i_def >= 0 and 0 <= i_use < i_def - len("\\termino{"):
            antes.append(t + " (usado antes de definirse)")
    R["D2"] = (not falt and not antes, (["sin definir: " + t for t in falt] + antes) or "ok")

    # D3 numeros: verify.py sin fallos y cada ID presente en verify.py y en el tex
    vp = os.path.join(build, "verify.py")
    det = []
    if not os.path.exists(vp):
        det.append("no hay verify.py")
    else:
        out = subprocess.run([sys.executable, "verify.py"], cwd=build, capture_output=True,
                             text=True, encoding="utf-8", errors="replace")
        if not re.search(r"FALLOS:\s*0\b", out.stdout):
            det.append("verify.py no acaba en «FALLOS: 0»")
        vsrc = open(vp, encoding="utf-8").read()
        for e in C.get("ejercicios", []):
            # el ID es el nombre del chk o su comienzo: chk("E3", …) o chk("E3 tobera: c2", …)
            if not re.search(r"['\"]%s(?=['\"\s:·.,])" % re.escape(e), vsrc):
                det.append("ID %s no esta en verify.py" % e)
            if ("\\ejid{%s}" % e) not in tex:
                det.append("ID %s no esta marcado con \\ejid en el .tex" % e)
    R["D3"] = (not det, det or "ok")

    # D4 escalera: resuelto/huecos/solo presentes, reservados ausentes del dossier entero
    det = []
    todo = ""
    for root, _, fs in os.walk(build):
        if any(x in root for x in ("hojas", "drills", "backup", "qa", "contratos")):
            continue
        for f in fs:
            if f.endswith(".tex") and "hoja" not in f.lower() and "drill" not in f.lower():
                todo += strip_comments(open(os.path.join(root, f), encoding="utf-8").read())
    for esc in C.get("escalera", []):
        for k in ("resuelto", "huecos", "solo"):
            if not esc.get(k) or ("\\ejid{%s}" % esc[k]) not in tex:
                det.append("%s: falta el peldaño «%s»" % (esc["tipo"], k))
        if not esc.get("reservados"):
            det.append("%s: ningun examen real reservado" % esc["tipo"])
        for r in esc.get("reservados", []):
            if ("\\ejid{%s}" % r) in todo:
                det.append("%s: el reservado %s aparece en el dossier" % (esc["tipo"], r))
    R["D4"] = (not det and bool(C.get("escalera")), det or "ok")

    # D5 soluciones por pasos: cada \begin{solucion} contiene \begin{pasos}; <=1 display por \paso
    det = []
    for m in re.finditer(r"\\begin\{solucion\}(.*?)\\end\{solucion\}", tex, re.S):
        body = m.group(1)
        if "\\begin{pasos}" not in body:
            det.append("solucion sin entorno pasos: " + body.strip()[:50].replace("\n", " "))
            continue
        for p in re.split(r"\\paso\b", body)[1:]:
            n = len(re.findall(r"\\\[|\\begin\{(?:equation|align|gather)\*?\}", p))
            n += max(0, len(re.findall(r"\\\\", "".join(re.findall(r"\\begin\{(?:align|gather)\*?\}(.*?)\\end", p, re.S)))))
            if n > 1:
                det.append("paso con %d ecuaciones: %s" % (n, p.strip()[:50].replace("\n", " ")))
    for m in re.finditer(r"\$([^$]{0,400})\$", tex):
        if m.group(1).count("=") > 3:
            det.append("cadena de igualdades en linea: $" + m.group(1)[:50] + "$")
    R["D5"] = (not det, det[:15] or "ok")

    # D6 visual: figuras del contrato existen; parrafos <=110 palabras; cada pagina con figura
    det = []
    for f in C.get("figuras", []):
        if ("\\label{%s}" % f) not in tex:
            det.append("falta la figura " + f)
    plain = re.sub(r"\\begin\{(tikzpicture|tabular|align\*?|equation\*?|pasos)\}.*?\\end\{\1\}", " ", tex, flags=re.S)
    # las listas (pasos, test, enumerados) no son «paredes de texto»: fuera del recuento de párrafos
    sin_listas = re.sub(r"\\begin\{(enumerate|itemize|multicols)\}.*?\\end\{\1\}", " ", plain, flags=re.S)
    for par in re.split(r"\n\s*\n", sin_listas):
        w = len(re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]{2,}", re.sub(r"\\[a-zA-Z]+|\$[^$]*\$", " ", par)))
        if w > 110:
            det.append("parrafo de %d palabras: %s" % (w, par.strip()[:50].replace("\n", " ")))
    if C.get("pdf") and C.get("paginas"):
        try:
            import pymupdf
            doc = pymupdf.open(os.path.join(build, C["pdf"]))
            a, b = C["paginas"]
            for n in range(a - 1, min(b, len(doc))):
                pg = doc[n]
                grande = [d for d in pg.get_drawings() if d["rect"].width > 40 and d["rect"].height > 40]
                if not pg.get_images() and len(grande) < 4:
                    det.append("pagina %d sin figura" % (n + 1))
        except ImportError:
            det.append("pymupdf no instalado: no se pudo comprobar figura por pagina")
    R["D6"] = (not det, det[:15] or "ok")

    # D7 accion: «Ahora tu» cada <= ~900 palabras de teoria (aprox. 2 paginas)
    det = []
    trozos = re.split(r"\\begin\{ahoratu\}", plain)
    for i, t in enumerate(trozos):
        w = len(re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]{2,}", re.sub(r"\\[a-zA-Z]+|\$[^$]*\$", " ", t)))
        if w > 900:
            det.append("tramo %d: %d palabras sin «Ahora tú»" % (i + 1, w))
    if len(trozos) < 2:
        det.append("ningun «Ahora tú» en el bloque")
    R["D7"] = (not det, det or "ok")

    # D8 nada se da por sabido
    pat = r"como (ya )?sabes|como (ya )?(viste|vimos)|recuerda que (ya )?(viste|vimos|diste)|(visto|dado|explicado) en clase|ya conoces|como recordar[aá]s|es bien sabido|evidentemente|trivialmente"
    hits = [m.group(0) for m in re.finditer(pat, tex, re.I)]
    R["D8"] = (not hits, hits[:10] or "ok")

    # D9 compila limpio
    det = []
    logname = os.path.splitext(C.get("pdf", "main.pdf"))[0] + ".log"
    lp = os.path.join(build, logname)
    if not os.path.exists(lp):
        det.append("no hay " + logname)
    else:
        lg = open(lp, encoding="utf-8", errors="replace").read()
        for name, rx in (("errores", r"^! "), ("overfull", r"Overfull \\hbox"), ("caracteres perdidos", r"Missing character")):
            n = len(re.findall(rx, lg, re.M))
            if n:
                det.append("%d %s" % (n, name))
    R["D9"] = (not det, det or "ok")

    # D10, D11: informes de revisor
    qa = os.path.join(build, "qa")
    for d in ("D10", "D11"):
        f = os.path.join(qa, "%s_%s.md" % (C["bloque"], d))
        ok = os.path.exists(f) and "VEREDICTO: PASA" in open(f, encoding="utf-8").readline().upper()
        R[d] = (ok, "ok" if ok else "pendiente de revisor (%s)" % os.path.basename(f))

    orden = ["D%d" % i for i in range(1, 12)]
    hechos = sum(1 for d in orden if R[d][0])
    print("BLOQUE %s · %s" % (C["bloque"], C.get("titulo", "")))
    for d in orden:
        ok, det = R[d]
        print("  [%s] %s" % ("OK" if ok else "NO", d))
        if not ok:
            for x in (det if isinstance(det, list) else [det]):
                print("        - " + str(x))
    print("OBJETIVOS: %d/11" % hechos)
    json.dump({d: R[d][0] for d in orden},
              open(os.path.join(os.path.dirname(cpath), C["bloque"] + "_estado.json"), "w"))

    if prog:
        cdir = os.path.dirname(cpath)
        filas, tot, ok_n = [], 0, 0
        for f in sorted(os.listdir(cdir)):
            if f.endswith("_estado.json"):
                st = json.load(open(os.path.join(cdir, f)))
                filas.append(f.replace("_estado.json", "") + "  " + " ".join(("✔" if st[d] else "✘") for d in orden))
                tot += 11; ok_n += sum(st.values())
        nb = len([f for f in os.listdir(cdir) if re.fullmatch(r"B\d+\.json", f)])
        tot = max(tot, nb * 11)
        pct = int(100 * ok_n / tot) if tot else 0
        k = pct * 20 // 100
        bar = "[" + "-" * max(0, k - 1) + (">" if k else "") + " " * (20 - k) + "] %d%%" % pct
        import datetime
        with open(prog, "w", encoding="utf-8") as fh:
            fh.write(bar + "\n" + datetime.datetime.now().strftime("%d/%m/%Y %H:%M") +
                     " · %d de %d objetivos cerrados\n" % (ok_n, tot) +
                     "      " + " ".join("D%-2d" % i for i in range(1, 12)).replace("  ", " ") + "\n" +
                     "\n".join(filas) + "\n")
        print(bar)
    sys.exit(0 if all(R[d][0] for d in orden[:9]) else 1)

if __name__ == "__main__":
    main()
