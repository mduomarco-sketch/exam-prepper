"""Fase 4 · plantilla de verificación (copiar a la carpeta de construcción como verify.py).

Regla: por cada resultado que aparece ESCRITO en el dossier, las hojas o el recap (ejemplos del
examen real, erratas, banco, simulacro, extras, claves de \\respuestas), añade una comprobación
que lo SUSTITUYA en la ecuación de origen y lo compare con el dato. Ejecuta hasta «FALLOS: 0».
Empieza el nombre de cada comprobación por el ID del ejercicio entre comillas ("E3 …", "X2 …",
"2021-P1 …"): qa_bloque.py (D3) busca cada ID del contrato aquí. Calcula también el resultado
equivocado más probable para el «si te sale X, es que…» de las claves.
Si una comprobación falla: el error está en el .tex (corrígelo allí), no en el test.

  chk(nombre, lhs, rhs)        valor (sympy), tolerancia relativa 1 %
  chku(nombre, lhs, rhs)       valor + DIMENSIONES + unidades (pint): lhs y rhs son Q(valor, "unidad")
  magnitud(nombre, q, rango)   sentido físico: q dentro de RANGOS[rango] (o de una tupla (min, max))

Evita sympy.solve con exponenciales (se cuelga): despeja a mano y comprueba sustituyendo.
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

from sympy import Float, pi, exp, log, sqrt, Rational, N
import pint

U = pint.UnitRegistry()
Q = U.Quantity
R = Float(8.314)
fails = 0


def _report(ok, name, detail):
    global fails
    fails += not ok
    print(f"{'OK ' if ok else 'XX '} {name:42s} {detail}")


def chk(name, lhs, rhs, tol=0.01):
    """Compara lhs (ecuación evaluada con el resultado escrito) con rhs (dato). Tolerancia relativa."""
    lhs, rhs = N(lhs), N(rhs)
    rel = abs(lhs - rhs) / max(abs(rhs), 1e-12)
    _report(rel < tol, name, f"{float(lhs):>12.5g} vs {float(rhs):>12.5g}")


def chku(name, lhs, rhs, tol=0.01):
    """Como chk, pero con unidades: falla si las dimensiones no coinciden (p. ej. kPa frente a kJ/kg)
    y compara en las unidades de rhs (convierte rpm↔rad/s, kJ↔J, bar↔kPa…)."""
    if lhs.dimensionality != rhs.dimensionality:
        _report(False, name, f"DIMENSIONES distintas: [{lhs.dimensionality}] vs [{rhs.dimensionality}]")
        return
    a, b = lhs.to(rhs.units).magnitude, rhs.magnitude
    rel = abs(a - b) / max(abs(b), 1e-12)
    _report(rel < tol, name, f"{a:>12.5g} vs {b:>12.5g} {rhs.units:~P}")


# Rangos de sentido físico (mín, máx), en las unidades en que se comparan.
# Generales: valen para cualquier asignatura.
RANGOS = {
    "rendimiento": (Q(0, ""), Q(1, "")),
    "temperatura": (Q(0, "K"), Q(3000, "K")),
    "presion_absoluta": (Q(0, "kPa"), Q(50_000, "kPa")),
    # Máquinas y Mecanismos (UPV, exámenes 2016–2026): ≈ una década de margen sobre lo observado
    # (q̇ 0,99–27 rad/s · I* 0,145–60 kg·m² · pares 0,1–610 N·m · m 2–8 mm · z 9–180).
    # Se compara el MÓDULO: el signo depende del convenio del profesor (compruébalo aparte).
    "velocidad_angular": (Q(0.05, "rad/s"), Q(1000, "rad/s")),
    "aceleracion_angular": (Q(0.01, "rad/s**2"), Q(1e4, "rad/s**2")),
    "inercia_generalizada": (Q(0.01, "kg*m**2"), Q(1000, "kg*m**2")),
    "par": (Q(0.01, "N*m"), Q(1e4, "N*m")),
    "fuerza": (Q(0.1, "N"), Q(1e6, "N")),
    "velocidad_lineal": (Q(1e-3, "m/s"), Q(100, "m/s")),
    "modulo_engranaje": (Q(0.5, "mm"), Q(25, "mm")),
    "numero_dientes": (Q(8, ""), Q(300, "")),
}


def magnitud(name, q, rango):
    """Comprueba que |q| (Quantity) cae en RANGOS[rango] o en una tupla (min, max) de Quantities.
    Compara el módulo: el signo depende del convenio; compruébalo con chk/chku."""
    lo, hi = RANGOS[rango] if isinstance(rango, str) else rango
    try:
        v = abs(q.to(lo.units).magnitude)
    except pint.DimensionalityError:
        _report(False, name, f"DIMENSIONES de {q.units:~P} no encajan con el rango {lo.units:~P}")
        return
    _report(lo.magnitude <= v <= hi.magnitude, name,
            f"{v:>12.5g} {lo.units:~P} en [{lo.magnitude:g}, {hi.magnitude:g}]")


# ---- Ejemplos (bórralos y escribe los tuyos) -------------------------------
# Resultado escrito: P = 90 N/cm² ⇒ Poiseuille devuelve el caudal del enunciado
# chk("2P P1a: Q con P=90", pi * 1**4 * 90 / (8 * 0.012 * 10), 294.5)
# Resultado escrito: t = 1380 h ⇒ mismo parámetro de Hollomon-Jaffe (Materiales)
# hj = lambda T, t, C: T * (C + log(t, 10)) / 1000
# chk("E4 Hp igual", hj(648, 1380, 20), hj(813, Rational(100, 3600), 20))
# Resultado escrito: ω3 = 12,4 rad/s ⇒ la ecuación de velocidades del lazo se cumple (dato: rpm)
# chku("MyM P1: ω3 del lazo", Q(118.4, "rpm"), Q(12.4, "rad/s"))
# Resultado escrito: tobera, c2 = 450 m/s ⇒ balance h1 + c1²/2 = h2 + c2²/2 con h en kJ/kg
# chku("Termo T3: balance tobera", Q(3200, "kJ/kg") - Q(3098.75, "kJ/kg"), Q(450, "m/s")**2 / 2)
# magnitud("Termo T5: η del ciclo", Q(0.38, ""), "rendimiento")

print("\nFALLOS:", fails)
