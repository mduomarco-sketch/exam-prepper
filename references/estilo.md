# Estilo: contenido y diseño

## Contenido
- **Habla al estudiante, no del proceso**: nada de «como avisa tu Formato.txt» ni de cómo se
  hizo el dossier.
- **Una idea por párrafo, párrafos cortos** (≤ 6 líneas). Si hace falta más, es una figura, una
  tabla o una lista de pasos.
- **Cada término nuevo**: definición llana + un ejemplo que lo es + uno que no lo es.
- **Cada ecuación nueva dice de dónde sale**; cada deducción acaba en «qué significa».
- **Anclas reales**: órdenes de magnitud y ejemplos cotidianos o de taller (un neumático, un
  compresor, una soldadura mal hecha) que hagan creíble el resultado.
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

## Diseño de las hojas diarias (B/N)
- Sin páginas ni bloques oscuros: portada y portadillas blancas; cabeceras y títulos de caja en
  gris ≤ 12 %; texto negro; barras de gráficos en grises y tramas.
- Comprueba con `scripts/preview.py pdf --ink-limit 0.12`: ninguna página por encima.
- No se genera dossier en B/N; estas reglas son para las hojas (las figuras deben leerse en gris).

## Reglas de maquetación aprendidas (aplícalas al escribir, no al corregir)
- Ecuaciones importantes de las cajas `demo` en línea propia (`$$…$$`); `\destaca` solo para
  1–2 resultados finales, nunca varias fracciones en línea seguidas.
- Títulos de `demo`/`examen` ≤ 45 caracteres para que no choquen con la etiqueta derecha.
- Símbolos químicos en fórmulas con `\mathrm{}`; unidades fuera de `\mathbf{}`.
- ✔ ✘ ★ ☐ siempre en `{\symb …}`; ↔ y ≈ como `$\leftrightarrow$` y `$\approx$`.
- Portadillas: corta el título con `\\` si pasa de ~22 caracteres.
- Formulario final en **una** página con su checklist: cajas `resumen` compactas
  (`\begin{resumen}[before skip=4pt,top=3pt,bottom=3pt]{…}`), `\footnotesize`, `\\[2pt]`.
- Test en `multicols` con `\raggedcolumns` y la macro `\tq` (pregunta en `\parbox`).
- Si no hay fechas, plan en días relativos (T−5 … T−1, Día T) y cuenta atrás con esos rótulos.
- Recuentos de portada/portadillas (nº de ejercicios, preguntas…) = los reales.

## Revisión visual (obligatoria)
1. Miniaturas con `scripts/preview.py`: forma general, tinta, páginas en blanco.
2. **Cada página a 85 dpi** con `scripts/review_pages.py main.pdf rev` y mira **todos** los
   pares: contenido y números, títulos huérfanos al pie, fórmulas partidas o que se tocan,
   cajas solapadas, tablas con huecos, leyendas que tapan datos, páginas medio vacías o con
   una sola caja suelta, portadillas en blanco. Corrige, recompila y revisa de nuevo las
   páginas afectadas. Igual con las hojas diarias.
