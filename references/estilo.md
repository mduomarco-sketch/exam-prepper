# Estilo: contenido y diseño

## Contenido
- **Orientado al examen**: cada explicación termina en «cómo se escribe en el examen».
  Lo que se puntúa es la justificación: hazla explícita en plantillas.
- **Razonamiento visible**: deducciones paso a paso, con el «por qué» de cada paso
  (p. ej. por qué el cambio funciona, por qué aparece $x^k$).
- **Toda la notación matemática en LaTeX**, nunca texto plano tipo `y_x` o `x^2`.
- Ejemplos sacados de los **exámenes reales** del usuario; los inventados, con el mismo formato.
- **Verifica cada solución** con sympy antes de escribirla (sustituye en la ecuación).
  Si algo no se puede verificar simbólicamente, revísalo dos veces a mano.
- Señala trampas de test con el caso real en que cayó.
- Usa el vocabulario y la notación **del profesor** (diapositivas), y avisa cuando dos
  materiales usen convenios distintos.
- Idioma del usuario, tono cercano y directo, sin relleno.

## Diseño (versión color)
- Paleta: navy `1B2A49` (títulos), teal `0F8B8D` (acento), coral `E4572E` (errores),
  amber `E8A317` (trucos/destacados), verde `2E9E5B` (plantillas/soluciones),
  morado `6C4AB6` (demostraciones), azul `2D6CDF` (teoremas), fondo `F4F6FA`.
- Tipografía: cuerpo Latin Modern (aspecto LaTeX clásico), títulos Poppins, matemáticas
  Latin Modern Math. Símbolos ✔ ✘ ⚠ ★ ◆ ☐ con DejaVu Sans.
- Secciones con número en círculo y regla teal; portadillas de parte a página completa;
  cajas con código de color fijo (ver cabecera de `preambulo_color.tex`).
- Visuales con propósito: gráfico de puntos por tema, diagramas de decisión TikZ,
  tablas con cabecera de color, pastillas de frecuencia (`\pill`), ecuación clave en `\destaca`.

## Diseño (versión impresión B/N)
- Sin páginas ni bloques oscuros: portada y portadillas blancas; cabeceras y títulos de caja en
  gris ≤ 12 %; texto negro; barras de gráficos en grises y tramas.
- Comprueba con `scripts/preview.py pdf --ink-limit 0.12`: ninguna página por encima.

## Revisión visual (obligatoria)
Genera hojas de miniaturas con `scripts/preview.py` y míralas: portadas, tablas, diagramas,
páginas medio vacías (añade `\clearpage` o compacta), títulos huérfanos al final de página,
cabeceras de tabla desalineadas. Amplía a 80 dpi las páginas dudosas.
