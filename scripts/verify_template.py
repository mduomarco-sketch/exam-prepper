"""Fase 4 · plantilla de verificación numérica (copiar a la carpeta de construcción como verify.py).

Regla: por cada resultado que aparece ESCRITO en el dossier o en las hojas (ejemplos del
examen real, erratas, banco, simulacro, extras), añade un chk() que lo SUSTITUYA en la
ecuación de origen y lo compare con el dato. Ejecuta hasta «FALLOS: 0».
Si un chk falla: el error está en el .tex (corrígelo allí), no en el chk.
Evita sympy.solve con exponenciales (se cuelga): despeja a mano y comprueba sustituyendo.
"""
import sys as _s
try:
    _s.stdout.reconfigure(encoding="utf-8")  # consolas Windows (cp1252)
except Exception:
    pass

from sympy import Float, pi, exp, log, sqrt, Rational, N

R = Float(8.314)
fails = 0


def chk(name, lhs, rhs, tol=0.01):
    """Compara lhs (ecuación evaluada con el resultado escrito) con rhs (dato). Tolerancia relativa."""
    global fails
    lhs, rhs = N(lhs), N(rhs)
    rel = abs(lhs - rhs) / max(abs(rhs), 1e-12)
    ok = rel < tol
    fails += not ok
    print(f"{'OK ' if ok else 'XX '} {name:42s} {float(lhs):>12.5g} vs {float(rhs):>12.5g}")


# ---- Ejemplos (bórralos y escribe los tuyos) -------------------------------
# Resultado escrito: P = 90 N/cm² ⇒ Poiseuille devuelve el caudal del enunciado
# chk("2P P1a: Q con P=90", pi * 1**4 * 90 / (8 * 0.012 * 10), 294.5)
# Resultado escrito: t = 1380 h ⇒ mismo parámetro de Hollomon-Jaffe
# hj = lambda T, t, C: T * (C + log(t, 10)) / 1000
# chk("2P P2: Hp igual", hj(648, 1380, 20), hj(813, Rational(100, 3600), 20))

print("\nFALLOS:", fails)
