---
name: exam-prepper
description: Crea un dossier completo de preparación de examen (PDF visual en LaTeX a color, versión imprimible B/N de bajo tóner y hojas de práctica diaria sin soluciones) a partir de los apuntes, diapositivas, ejercicios y exámenes resueltos de una carpeta o proyecto. Úsala cuando el usuario diga «ExamPrepper», «prepárame el examen/parcial», «hazme un dossier», «quiero estudiar para el examen de X» o suba material de una asignatura con un examen próximo, aunque no nombre la skill; y con un simple «empieza» solo si la carpeta o el proyecto contiene material de una asignatura (apuntes, diapositivas, exámenes). No la uses para un «empieza» en un proyecto de código u otra tarea. Entrevista al estudiante, analiza los exámenes reales, verifica cada solución y entrega un plan de estudio día a día.
---

# ExamPrepper

Convierte el material de una asignatura en el mejor dossier posible para **sacar buena
o muy buena nota en un examen concreto**. El centro de todo son los **exámenes reales**:
el temario explica, los exámenes deciden qué se estudia y cómo se escribe la respuesta.

**Entregables (por defecto los tres):**
1. **Dossier visual a color** (30–45 págs., LaTeX/XeLaTeX).
2. **Dossier imprimible B/N** de bajo consumo de tóner (versión aparte; el original no se toca).
3. **Hojas de práctica diaria** imprimibles, una por día del plan, **sin soluciones**.

## Disparador
Si el usuario solo dice **«empieza»** (o similar) en una carpeta o proyecto con material de una
asignatura (si no lo hay, esta skill no aplica), arranca el flujo completo sin pedir más explicaciones: inventario → análisis → entrevista →
construcción → verificación → entrega.

## Flujo de trabajo

### Fase 0 · Entorno
- Claude Code: el material está en el directorio de trabajo. claude.ai: archivos del proyecto
  (`/mnt/project`), subidas (`/mnt/user-data/uploads`) y conectores disponibles.
- Ejecuta `bash scripts/check_env.sh` (XeLaTeX, paquetes, guionización en español, fuentes,
  sympy, PyMuPDF/pdftoppm). Instala lo que falte si se puede; si no, sigue con los fallbacks.
- **Si no hay LaTeX** (típico en Windows): pregúntalo en la **primera ronda de la entrevista**
  y, con el sí, lanza la instalación **en segundo plano** nada más tener la respuesta
  (`winget install --id MiKTeX.MiKTeX -e --silent --accept-package-agreements
  --accept-source-agreements --scope user`; tarda ~20 min). Mientras tanto escribe todo el
  `.tex` y verifica las soluciones. Al terminar: `initexmf --set-config-value=[MPM]AutoInstall=1`
  y `fc-cache -f`. `build.sh` ya busca MiKTeX en su ruta de usuario.
- **Windows sin poppler:** usa PyMuPDF (`import pymupdf`) para extraer texto (`page.get_text()`)
  y rasterizar (`page.get_pixmap(dpi=…)`). Con `pdftotext` usa siempre `-enc UTF-8`.
- **Ediciones con LaTeX dentro:** nunca uses `sed` ni `python - <<EOF` con cadenas que
  contengan `\` (se convierten en `\t`, `\e`… y rompen el archivo). Escribe el script en un
  archivo con la herramienta de escritura usando `r"..."` y `assert old in s` antes de cada
  sustitución. Ver `references/latex_gotchas.md` (sección «Entorno y shell»).
- Trabaja en una carpeta de construcción propia (p. ej. `exam-prepper-build/`) y copia ahí
  `assets/preambulo_color.tex`, `assets/preambulo_bn.tex`, las plantillas y
  `scripts/build.sh`.

### Fase 1 · Inventario y lectura completa
Lee **todo** el material con atención antes de preguntar nada. Busca en la carpeta archivos
`Formato.txt` / notas del usuario: describen cómo es cada prueba (test, problemas, prácticas)
y mandan sobre tus suposiciones. Detecta duplicados (mismo md5) para no leerlos dos veces y
rasteriza los PDF escaneados (exámenes resueltos a mano) para leerlos como imagen.
Sigue `references/analisis_examenes.md`: clasifica archivos, extrae el texto, rasteriza lo que
no se lea bien, construye la radiografía de exámenes (problema-tipo × año con puntos, frases
literales repetidas, demostraciones pedidas, patrones, test), detecta erratas y material que no
entra, y agrupa el temario en bloques.

Al terminar, enseña al usuario un **resumen breve del análisis**: qué entra, cómo es el examen,
qué se repite cada año y qué erratas has encontrado. Esto le demuestra que has leído su material
y le sirve por sí solo.

### Fase 2 · Entrevista
Sigue `references/entrevista.md`: rondas cortas (≤ 3 preguntas, con botones si la herramienta
existe). Confirma lo que ya has deducido en vez de preguntarlo. Datos imprescindibles: examen y
temario, **fecha** (→ nº de días), **horas al día**, **puntos débiles**, nota objetivo y formatos.
Cierra con un resumen de lo que vas a construir y empieza.

Si el usuario prefiere aprender bloque a bloque en la conversación antes del dossier, usa
`references/modo_tutor.md`.

### Fase 3 · Construcción
- Estructura: `references/estructura_dossier.md` (orden fijo de secciones).
- Estilo de contenido y diseño: `references/estilo.md`.
- Plantilla: `assets/main_template.tex` con `preambulo_color.tex`. Define `\asignatura` y
  `\cabecera` antes del `\input`. Divide el dossier en varios `.tex` (intro, parte1, …, parte4)
  y escríbelo **por partes, compilando cada una** con `bash scripts/build.sh main.tex`.
- El **plan de estudio** reparte el temario en los días disponibles. Da más tiempo a los
  puntos débiles. Cada bloque del plan cita la sección (§), las demostraciones (D#), los
  ejercicios (E#), el test (T#) y los exámenes reales concretos. El penúltimo día es el
  simulacro; el último, solo formulario. Mantén la numeración coherente entre el plan, las
  secciones y las hojas diarias.
- **Ejercicios y simulacro** con el formato y los pesos de los exámenes reales. Incluye en el
  simulacro alguna variante que no haya salido aún.
- **Calcula primero, escribe después:** antes de redactar ejercicios nuevos, fija los datos y
  obtén todas las soluciones con un script `verify.py` en la carpeta de construcción. Así el
  texto se escribe ya con los números correctos.
- **Test (4 opciones):** usa siempre la macro `\tq{enunciado}{a}{b}{c}{d}`, definida en los
  dos preámbulos (no la redefinas), **una pregunta por línea** y en el mismo `.tex` que las
  cajas `ejer` del banco, para que `make_hojas.py` copie las preguntas. Reparte las respuestas
  correctas entre a/b/c/d (comprueba la distribución antes de escribir la clave).
- **Banco:** títulos de los ejercicios con la forma `\begin{ejer}{E7 · tema …}` (número, espacio,
  `·`); es lo que busca `make_hojas.py`.
- Si el material no permite reproducir gráficas (diagramas CCT, curvas de catálogo), da en el
  enunciado del ejercicio el valor «leído» y remite a las figuras originales para practicar
  la lectura. Dilo explícitamente en el banco y en la entrega.
- Comprueba que los **recuentos** que escribes (portada, portadillas, «incluye») coinciden con
  lo que de verdad hay (nº de ejercicios, de preguntas de test, de páginas…).

### Fase 4 · Verificación (no te la saltes)
1. **Matemáticas:** verifica con sympy **cada** solución del dossier y de las hojas
   (ejemplos resueltos del examen real, erratas, banco, simulacro y extras) **sustituyendo el
   resultado escrito en la ecuación de origen**. Plantilla: `scripts/verify_template.py`
   (función `chk`, tolerancia 1 %). Ejecuta hasta `FALLOS: 0`; si algo falla, corrige el
   `.tex`, no el test. No uses `sympy.solve` con exponenciales (se cuelga): despeja en
   forma cerrada y comprueba sustituyendo.
2. **Compilación:** 0 errores, 0 overfull y **0 «Missing character»** (`scripts/build.sh`,
   3 pasadas; termina con código ≠ 0 y «BUILD: FALLA» si queda alguno, «BUILD: OK» si no).
   Problemas típicos y su solución en `references/latex_gotchas.md`.
3. **Revisión visual página a página (obligatoria, antes de entregar):**
   `python3 scripts/review_pages.py main.pdf rev` y **mira todos los pares** `rev/p01.png`,
   `p03.png`… (a 85 dpi se lee el texto; las miniaturas de `preview.py` no bastan para esto).
   En cada página comprueba:
   - **Contenido:** números y recuentos correctos y coherentes con el resto del dossier.
   - **Títulos:** que ninguno quede huérfano al pie de página.
   - **Fórmulas:** que no estén partidas ni se toquen entre líneas.
   - **Cajas y tablas:** cajas que no se monten entre sí, tablas sin huecos entre palabras,
     leyendas que no tapen datos.
   - **Página y portadillas:** que no haya páginas medio vacías ni con una sola caja suelta,
     y que las portadillas no salgan en blanco.

   Corrige, recompila y vuelve a mirar las páginas afectadas. Haz lo mismo con las hojas
   diarias; la versión B/N basta con revisarla en miniaturas.

### Fase 5 · Versiones imprimibles
- **B/N:** genéralo **al final**, cuando el color ya esté revisado (si cambias el color, borra
  `bn/*.tex` y regenera): `python3 scripts/make_print_version.py <carpeta_color> <carpeta_bn>`
  (copia ya `preambulo_bn.tex` y `build.sh`, omite los `hojas*.tex` y avisa de los colores que
  no ha podido convertir: revísalos a mano), compila y comprueba con
  `scripts/preview.py <pdf> <dir> --ink-limit 0.12`. Ninguna página debe superar el límite ni
  salir en blanco.
- **Hojas diarias:** escribe `hojas_src.tex` a partir de `assets/hojas_template.tex`
  (preámbulo B/N) y genera `hojas.tex` con
  `python3 scripts/make_hojas.py <tex_del_banco> hojas_src.tex hojas.tex`.
  Las líneas `%%E 1 2`, `%%T 1-8` y `%%PQ 1-4` copian del dossier los ejercicios, el test y las
  preguntas de prácticas, con la misma numeración y sin soluciones. Para cada día escribe tú:
  - los **enunciados literales** de los exámenes reales y del boletín, con su tiempo objetivo;
  - 1–2 ejercicios extra nuevos (X1, X2… correlativos en todas las hojas), verificados en
    `verify.py`, sin desarrollo en la hoja del día;
  - las casillas ☐ de lo que hay que escribir de memoria y la tabla de autoevaluación;
  - al final del documento, la **clave de los extra** (`\clavextra`, solo el resultado final de
    cada X#): sin ella el alumno no puede comprobar lo que ha hecho.

  `make_hojas.py` se detiene con un mensaje claro si un `%%E`/`%%T`/`%%PQ` pide algo que no
  existe en el banco: corrige la referencia (o el banco), no el script.

  Si no hay fechas reales, deja `\rule{2.5cm}{0.4pt}` para que el alumno las escriba.

### Fase 6 · Entrega
- Copia los PDF a la carpeta de salida: `/mnt/user-data/outputs/` en claude.ai, y la carpeta
  del usuario en Claude Code. En claude.ai, preséntalos con `present_files`. Después de copiar,
  comprueba el nº de páginas de los archivos entregados (que sean la última versión).
- Avisa de los **límites honestos**: un solo examen real (sin estadística entre años),
  gráficas no reproducidas, prácticas sin documentación (explicadas con el proceso estándar)
  y erratas oficiales que cambian el resultado.
- Mensaje final breve: qué contiene cada archivo, el primer paso del plan para hoy, y la
  oferta de corregir sus ejercicios (foto o texto) con criterio de examen.
- No narres el proceso técnico. El usuario quiere saber qué tiene y qué hacer ahora.

## Principios
- **El examen manda.** Si algo nunca se pregunta, va reducido y marcado como «test».
- **La justificación puntúa.** Plantillas de respuesta con cada comprobación que piden las
  soluciones oficiales: hipótesis, casos excluidos, comprobaciones finales.
- **Razonamiento visible** y **todas las ecuaciones en LaTeX**, también en el chat.
- **Honestidad sobre el material.** Señala erratas solo después de verificarlas, y di
  cuándo un resultado oficial es correcto aunque haya una errata intermedia.
- **Respeta la notación del profesor** y avisa cuando dos fuentes usen convenios distintos.
- **No dupliques contenido:** las demostraciones viven en su sección y la teoría las referencia.
