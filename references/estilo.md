# Estilo: contenido y diseño

## Contenido
- **Habla al estudiante, no del proceso**: nada de «como avisa tu Formato.txt» ni de cómo se
  hizo el dossier. Sin alusiones personales: el dossier se comparte con compañeros.
- **Una idea por párrafo, párrafos cortos** (≤ 6 líneas; `qa_checks` corta en 110 palabras). Si
  hace falta más, es una figura, una tabla o una lista de pasos.
- **Cada término nuevo** (`\termino{}`): definición llana + un ejemplo que lo es + uno que no lo es.
- **Cada ecuación nueva dice de dónde sale**; cada deducción acaba en «qué significa».
- **Anclas reales**: órdenes de magnitud y ejemplos cotidianos o de taller (un neumático, un
  compresor, una soldadura mal hecha) que hagan creíble el resultado.
- **Nunca fórmulas encadenadas en línea** (más de 3 «=» seguidos): una ecuación por línea.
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

## Contenido en asignaturas aplicadas
- **Procedimiento antes que teoría**: en cada problema-tipo, primero «qué te piden y cómo se
  reconoce», luego el `procedimiento` con los pasos que puntúan y, después, solo la teoría que
  justifica cada paso.
- **Unidades siempre**: datos y resultados con unidad (SI salvo que el profesor use otras);
  señala las conversiones peligrosas (rpm → rad/s, °C → K, bar → kPa, mm → m) como `trampa`.
- **Dibuja como en el examen**: DSL con todas las fuerzas y pares (también los que se anulan),
  ejes y convenio de signos visibles; lazos vectoriales con el sentido de cada $\vec r_i$ y
  el ángulo medido desde el eje que usa el profesor.
- **Modelos con su validez**: cada `modelo` dice cuándo deja de valer la hipótesis.
- **Orden de magnitud**: cierra cada ejemplo resuelto con una línea de sentido físico
  («$\eta=0{,}38$: razonable para un ciclo Rankine simple»).

## Diseño (versión color)
- Paleta: navy `1B2A49` (títulos), teal `0F8B8D` (acento), coral `E4572E` (errores),
  amber `E8A317` (trucos/destacados), verde `2E9E5B` (plantillas/soluciones),
  morado `6C4AB6` (demostraciones), azul `2D6CDF` (teoremas y `procedimiento`), fondo `F4F6FA`.
  Módulos de ingeniería: `procedimiento` azul con barra sólida, `modelo` teal con barra sólida,
  `dsl` marco navy claro, `abaco` borde amber, `mapa` navy. En los diagramas: fuerzas coral,
  vectores del lazo azul, cuerpos en `fondo`, apoyos rayados en gris.
- Tipografía: cuerpo Latin Modern (aspecto LaTeX clásico), títulos Poppins, matemáticas
  Latin Modern Math. Símbolos ✔ ✘ ⚠ ★ ◆ ☐ con DejaVu Sans.
- Secciones con número en círculo y regla teal; portadillas de parte a página completa;
  cajas con código de color fijo (ver cabecera de `preambulo_color.tex`).
- Visuales con propósito: gráfico de puntos por tema, diagramas de decisión TikZ,
  tablas con cabecera de color, pastillas de frecuencia (`\pill`), ecuación clave en `\destaca`.

## Diseño B/N (hojas diarias, y dossier B/N si se pide)
- Sin páginas ni bloques oscuros: portada y portadillas blancas; cabeceras y títulos de caja en
  gris ≤ 12 %; texto negro; barras de gráficos en grises y tramas.
- Comprueba con `scripts/preview.py pdf --ink-limit 0.12`: ninguna página por encima.
- Las figuras de las hojas tienen que leerse impresas en gris (contraste, sin fondos oscuros).

## Nada partido entre páginas (regla del alumno, obligatoria)
- **Ninguna caja, tabla, figura ni fórmula se divide entre dos páginas.** Las cajas son
  `unbreakable` por defecto en los dos preámbulos (estilo `base`); no añadas `breakable`.
- Si una caja no cabe en una página (p. ej. «así cayó» con la imagen del enunciado y la
  resolución), **divídela en dos cajas lógicas** (enunciado / resolución), nunca la cortes.
- **Nunca cajas dentro de `multicols`** (las columnas no pueden equilibrar cajas rígidas y
  la caja acaba partida o desbordada). Dos cajas lado a lado van en dos
  `minipage[t]{0.485\linewidth}` seguidas (`\hfill` entre ellas): forman una unidad que no se
  parte. `multicols` solo para texto, listas y preguntas de test.
- Las listas largas (test) pueden continuar en la página siguiente, pero **solo entre
  preguntas completas** (cada `\tq` es una unidad).
- Ningún título al pie: `\section` y `\subsection` reservan espacio con `\Needspace`.
- Compruébalo con `python3 scripts/check_breaks.py main.pdf` («CORTES: OK») además de la
  revisión visual.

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
