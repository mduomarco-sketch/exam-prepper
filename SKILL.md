---
name: exam-prepper
description: Prepara un examen como lo haría un alumno brillante y estratégico, en asignaturas teóricas y aplicadas de ingeniería (matemáticas, mecanismos, termodinámica, materiales, resistencia…). Hace ingeniería inversa de los exámenes reales, valida contigo un mapa de la asignatura y entrega un dossier que sustituye a la clase (PDF visual en LaTeX a color) y hojas de práctica diaria imprimibles en B/N con las respuestas al final de cada hoja; si se pide, también un recap final y una versión B/N del dossier. Parte de los apuntes, diapositivas, ejercicios y exámenes resueltos de una carpeta o proyecto. Úsala cuando el usuario diga «ExamPrepper», «prepárame el examen/parcial», «hazme un dossier», «quiero estudiar para el examen de X» o suba material de una asignatura con un examen próximo, aunque no nombre la skill; y con un simple «empieza» solo si la carpeta o el proyecto contiene material de una asignatura (apuntes, diapositivas, exámenes). No la uses para un «empieza» en un proyecto de código u otra tarea. Entrevista al estudiante, analiza los exámenes reales, verifica cada solución, pasa un control de calidad con revisores independientes y entrega un plan de estudio realista.
---

# ExamPrepper

Convierte el material de una asignatura en el mejor dossier posible para **sacar buena
o muy buena nota en un examen concreto**. Trabaja con la mentalidad de un **alumno brillante y
estratégico**: no resume a ciegas. Primero hace **ingeniería inversa de los exámenes reales**,
entiende la **narrativa** de la asignatura (qué problema resuelve cada bloque y cómo se
encadenan), traza un **plan de ataque** y solo entonces diseña un dossier **a medida**.
El temario explica; los exámenes deciden qué se estudia y cómo se escribe la respuesta.

Vale igual para asignaturas teóricas (demostraciones) que aplicadas (lazos vectoriales, DSL,
modelado físico, lectura de diagramas y catálogos, diseño iterativo): cada bloque se trata
según **lo que de verdad pide su examen**.

**Entregables**
- **Siempre:**
  1. **Dossier visual a color** (30–45 págs. orientativas, LaTeX/XeLaTeX). Se lee en pantalla.
  2. **Hojas de práctica diaria** en B/N, imprimibles, una por día del plan, **con las
     respuestas al final de cada hoja** (página aparte).
- **Opcionales** (se preguntan en la última ronda de la entrevista; si el usuario no contesta,
  **no se generan**; se pueden pedir después, en la entrega o más tarde, sin rehacer nada):
  3. **Recap final** (8–15 págs.): un problema-tipo por página, para la última tarde.
  4. **Dossier en B/N** de bajo consumo de tóner, para imprimir.

No generes guías de vídeos ni otros PDF salvo que el usuario los pida expresamente.

**Reglas que mandan sobre todo lo demás:**
- El dossier **sustituye a la clase**: quien no ha ido debe poder entenderlo y hacer los
  ejercicios sin preguntar a nadie. Lee `references/criterios_pedagogicos.md` **antes de
  diseñar** (C0 completo desde cero; C1 método propio de la asignatura; C2 comprobar fácil;
  C3 visual; C4 teoría con acciones; C5 plan honesto).
- **Contenido completo desde cero. Nunca se omite ni se abrevia nada porque «ya se dio en clase»
  o «ya lo sabe».** El dossier **se comparte con compañeros**: sin «como ya sabes» ni alusiones
  a la situación personal del estudiante o a la conversación. El nivel que declare el
  estudiante solo decide dónde va más práctica y más avisos, nunca qué se quita. Si la
  explicación completa no cabe en las páginas orientativas, crece el dossier; se recorta
  redundancia, no explicación. (Lo que **nunca se pregunta** sí va reducido y marcado «test».)
- **Se construye por bloques con contrato y definición de «terminado» comprobable**
  (`references/workflow_bloques.md`, léelo antes de la Fase 2b). Nunca se escribe el dossier
  entero para revisarlo al final, y cada paso tiene tope de tokens: si se alcanza sin cerrar,
  se para y se informa.
- **Nada se entrega sin pasar el control de calidad** del nivel elegido en la entrevista
  (`references/control_calidad.md`). Si no pasa, se corrige o se rehace.
- Si en la carpeta hay `preferencias.md`, `README.md`, `INSTRUCCIONES_DOSSIER.md` o un plan
  maestro del usuario, **mandan** sobre los valores por defecto de esta skill y lo que ya
  digan no se pregunta.

## Disparador
Si el usuario solo dice **«empieza»** (o similar) en una carpeta o proyecto con material de una
asignatura (si no lo hay, esta skill no aplica), arranca el flujo completo sin pedir más
explicaciones: exámenes → síntesis estratégica y Mapa Mental → entrevista con validación →
diseño → construcción por bloques → verificación → hojas → control de calidad → entrega.

## Flujo de trabajo

### Fase 0 · Entorno
- Claude Code: el material está en el directorio de trabajo. claude.ai: archivos del proyecto
  (`/mnt/project`), subidas (`/mnt/user-data/uploads`) y conectores disponibles.
- Ejecuta `bash scripts/check_env.sh` (XeLaTeX, paquetes, guionización en español, fuentes,
  sympy, pint, PyMuPDF/pdftoppm). Instala lo que falte si se puede; si no, sigue con los
  fallbacks.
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
  `assets/preambulo_color.tex`, `assets/preambulo_bn.tex` (lo usan las hojas), las plantillas,
  `scripts/build.sh`, `scripts/check_breaks.py` y `scripts/qa_checks.py`.

### Fase 1 · Ingeniería inversa de los exámenes → Síntesis estratégica → Mapa Mental
Sigue `references/analisis_examenes.md`. El orden es **obligatorio**:
1. **Empieza SIEMPRE por los exámenes reales** (y `Formato.txt`/notas del usuario, que mandan
   sobre tus suposiciones), luego las soluciones oficiales y solo después diapositivas y
   apuntes, que lees **para responder a lo que piden los exámenes**, no para resumirlos.
   Lee **todo** el material con atención: detecta duplicados (md5) y rasteriza los escaneados
   (exámenes resueltos a mano) para leerlos como imagen.
2. Construye la **radiografía** (problema-tipo × año con puntos, frases literales repetidas,
   patrones, test) y clasifica **cada bloque** por su arquetipo: teórico-demostrativo,
   modelado físico, lazos vectoriales/DSL, lectura de diagramas/catálogos, diseño iterativo o
   respuesta breve.
3. Extrae los **procedimientos paso a paso que se exigen para aprobar** (con las comprobaciones
   que puntúan y dónde se pierde la nota), la **narrativa** que une los bloques, las trampas y
   las erratas (verificadas).
4. Anota **qué gráficas** se usan en cada problema del examen y del boletín (tipo de figura,
   qué se entra y qué se lee) y cuántos puntos dependen de leerlas: decide si hacen falta
   fichas de gráficas (`references/graficas.md`). Contrasta las lecturas oficiales con la
   figura: a veces la solución lee mal o el escaneo está deformado.
5. Escribe la **Síntesis estratégica** en `sintesis.md` (plantilla `assets/sintesis_template.md`)
   en la carpeta de construcción: es la fuente de verdad de **qué** se estudia (bloques, pesos,
   procedimientos, qué se reduce). El diseño, el plan y las hojas salen de aquí.
6. Enseña al usuario el **Mapa Mental** en el chat, **de tú a tú y como un experto** (≤ 25 líneas):
   de qué va realmente la asignatura, bloques con su arquetipo y peso real, los 3–5
   procedimientos que deciden el aprobado, lo que se puede reducir, erratas y límites del
   material. Le demuestra que has leído su material y le sirve por sí solo.
   **No escribas ni una línea de LaTeX antes de esto.**

### Fase 2 · Entrevista (con un único punto de validación)
Sigue `references/entrevista.md`: rondas cortas (≤ 3 preguntas, con botones si existen).
Confirma lo que ya has deducido en vez de preguntarlo.
- **Ronda 1 (al principio):** propone la **visión estructural** del dossier (núcleo por bloques
  y módulos, qué se reduce, orden según la narrativa) y pide validarla: es el **único**
  checkpoint; si hay cambios, actualiza `sintesis.md` y sigue sin volver a preguntar. En la
  misma ronda: **fecha del examen** y **nivel de control de calidad** (estándar o completo,
  con su coste orientativo en tokens; ver `references/control_calidad.md` §0).
- **Ronda 2 · el estudiante:** **cómo estudia de verdad** (cuántos días antes empieza, horas
  reales, qué planes anteriores no cumplió), **otros exámenes cercanos**, **puntos débiles** y
  nota objetivo. El nivel de partida solo reparte la práctica; **no** decide qué teoría entra.
- **Ronda 3 · el producto:** **una sola pregunta de opción múltiple** con los entregables
  opcionales (recap final · dossier en B/N · nada más), cada uno explicado en una línea; y lo
  que el profesor valore o lo que funcionó en dossiers anteriores. Si ya está en
  `preferencias.md`, no se pregunta.

Anota todas las respuestas en `sintesis.md` §8. Si el usuario no contesta o dice «tú decides»:
sigue con tu visión, nivel de QA **estándar** y **sin** entregables opcionales.

Si el usuario prefiere aprender bloque a bloque en la conversación antes del dossier, usa
`references/modo_tutor.md`.

### Cómo se reparte el trabajo (coste y progreso)
- **De uno en uno.** Si hay varias asignaturas, se construye una cada vez y con un solo agente
  activo; nada de construcciones en paralelo (agotan el límite de uso del usuario).
- **El modelo principal planifica y controla**: síntesis, diseño, contratos, corrección de los
  números (`verify.py`), decidir qué se cambia y revisar lo que le devuelven. El trabajo
  repetitivo (redactar soluciones según un guion, figuras TikZ a partir de una descripción,
  claves y «porqués», regenerar hojas, compilar y arreglar LaTeX, mirar páginas renderizadas)
  se delega en subagentes **Opus con esfuerzo medio** (`model: "opus"`, `effort: "medium"`),
  con encargos acotados: archivos exactos, qué cambiar, formato y cómo comprobarlo.
- Los revisores del control de calidad se lanzan **uno cada vez** y dejan su informe completo
  en `exam-prepper-build/qa/`, para que quien corrige lo lea de ahí.
- **Progreso visible y objetivo.** `PROGRESO.txt` en la carpeta de la asignatura lo escribe
  `qa_bloque.py --progreso`: barra `[------------>       ] 60%` = objetivos D cerrados / totales,
  y tabla bloque × D1…D11. Solo avanza cuando el script o un revisor cierra un objetivo. La
  misma barra encabeza cada aviso al usuario.

### Fase 2b · Diseño (antes de escribir LaTeX)
`sintesis.md` dice **qué** se estudia; `DISEÑO.md` (una página, en la carpeta de construcción)
dice **cómo** se convierte en dossier, y los contratos de bloque salen de él:
- **Método de estudio de esta asignatura** (criterio C1) y por qué.
- **Bloques** = los de `sintesis.md` §3 (4–6; uno por posición de examen o tema, más un bloque
  final de hojas y simulacro), con su arquetipo y sus módulos.
- **Reparto de páginas y de ejercicios** según el peso de cada bloque en la nota.
- **Lista de figuras** por bloque (qué dibujo de pizarra, qué gráfica de examen, de dónde sale)
  y fichas de gráficas G# si hacen falta.
- **Escalera por tipo de problema** (resuelto → con huecos → solo → examen real reservado) y
  lista de «Ahora tú».
- **Plan**: días reales, tarea principal de cada día, ★ mínimo viable, días libres y colchón.

Después escribe `contratos/Bn.json` de cada bloque (formato en la cabecera de
`scripts/qa_bloque.py`): cobertura, términos, ejercicios, escalera y figuras, copiados del
diseño. Si el diseño no cumple los cinco criterios sobre el papel, el dossier tampoco los
cumplirá.

### Fase 3 · Construcción (por bloques)
No empieces un bloque hasta que el anterior esté **terminado** según el nivel de QA elegido
(`references/workflow_bloques.md` §3–§4). Por bloque: contrato → números en `verify.py` →
redacción → `qa_bloque.py` → revisión → como mucho 2 vueltas → siguiente.
Marca cada ejercicio con `\ejid{ID}`, cada término nuevo con `\termino{}` y cada solución con
`solucion` + `pasos`. Reserva exámenes reales (no aparecen en el dossier) para la parte C de
las hojas.

- **Estructura a medida, dictada por `sintesis.md` y `DISEÑO.md`**, no por un molde: esqueleto
  fijo (Radiografía · Mapa · Cómo usar + Plan · … · Banco · Simulacro · Soluciones · Formulario)
  y un **núcleo modular** que se compone bloque a bloque con los módulos de su arquetipo
  (`references/estructura_dossier.md` §2). En asignaturas aplicadas las «Demostraciones» se
  sustituyen por **Procedimientos, diagramas (DSL/lazos) y modelos**; definiciones-teoremas-
  demostraciones quedan como *fallback* para los bloques teóricos.
- Módulos LaTeX (en los dos preámbulos): `procedimiento` (+ `\comprueba`), `modelo` (+ `\mparte`),
  `dsl` (estilos TikZ `cuerpo`, `apoyo`, `fuerza`, `vec`, `cota`, `\ejes`), `abaco`
  (+ `\leido`), `mapa` (estilos `raiz`, `bloque`, `idea`, `enlace`), `ahoratu` + `\pistas`,
  `ficha` + `\anotada`/`\dosfig`/`\lect` (gráficas) y `solucion` + `pasos`.
- Criterios: `references/criterios_pedagogicos.md` (obligatorios). Estilo de contenido y
  diseño: `references/estilo.md`.
- Plantilla: `assets/main_template.tex` con `preambulo_color.tex`. Define `\asignatura` y
  `\cabecera` antes del `\input`. Un `.tex` por bloque, **compilando cada uno** con
  `bash scripts/build.sh main.tex`.
- El **plan de estudio** usa los días que el estudiante va a estudiar de verdad (criterio C5),
  no todos los que faltan. Da más tiempo a los puntos débiles y ordena los bloques según la
  narrativa (lo que alimenta a otro va antes). Cada día es una **lista ordenada de tareas con
  su tiempo** (sin franjas mañana/tarde/noche), con el ★ mínimo viable marcado. Cita la
  sección (§), los procedimientos (PR#) o demostraciones (D#), los ejercicios (E#), el test
  (T#), las fichas y lecturas de gráficas (G#, L#) y los exámenes reales concretos. Incluye días
  libres, un día de colchón, el simulacro y, después, una **ficha de fallos**; el último día,
  formulario (y recap, si se ha pedido). Si hay un plan maestro para varias asignaturas, las
  fechas salen de ahí. Mantén la numeración coherente entre el plan, las secciones y las hojas.
- **Teoría con acciones:** cada bloque de 1–2 páginas termina en una caja `ahoratu`. Cada parte
  incluye **«así cayó en el examen»** como **un** ejemplo resuelto paso a paso (una ecuación
  por línea, el porqué de cada paso, figura) **o** como enunciado + `\pistas{}{}{}` para
  intentarlo; nunca como solución en párrafo.
- **Visual:** en asignaturas descriptivas o físicas, cada concepto principal lleva su figura
  (de las diapositivas con `extract_figs.py`, anotada, o propia en TikZ).
- **Ejercicios y simulacro** con el formato y los pesos de los exámenes reales. Incluye en el
  simulacro alguna variante que no haya salido aún.
- **Calcula primero, escribe después:** antes de redactar ejercicios nuevos, fija los datos y
  obtén todas las soluciones con `verify.py` en la carpeta de construcción. Así el texto se
  escribe ya con los números correctos.
- **Test (4 opciones):** usa siempre la macro `\tq{enunciado}{a}{b}{c}{d}`, definida en los
  dos preámbulos (no la redefinas), **una pregunta por línea** y en el mismo `.tex` que las
  cajas `ejer` del banco, para que `make_hojas.py` copie las preguntas. Reparte las respuestas
  correctas entre a/b/c/d (comprueba la distribución antes de escribir la clave).
- **Banco:** títulos de los ejercicios con la forma `\begin{ejer}{E7 · tema …}` (número, espacio,
  `·`); es lo que busca `make_hojas.py`.
- **Gráficas:** si los exámenes se resuelven leyendo figuras (curvas de catálogo, diagramas CCT,
  ábacos…), el dossier **debe** enseñar a leerlas **dentro del tema donde se usan** (ficha G#
  junto a su teoría y su problema tipo), no en un atlas separado al final ni con decenas de
  ejemplos generados por script: 1 ficha por tipo de gráfica + 2–3 lecturas para hacer. No basta
  con dar el valor «leído» en el enunciado. Técnica en `references/graficas.md` (extraer,
  calibrar con `calib_grid.py`, dibujar la lectura con `\anotada`, lecturas `\lect` que pasan a
  las hojas con `%%L`). Los `examples/atlas_graficas_ejemplo*.tex` son modelo **de las fichas y
  macros**, no de la extensión ni de la colocación. En los ejercicios de cálculo puedes seguir
  dando el valor leído, pero remite a la ficha G#. Si el material no permite reproducir una
  gráfica, dilo en el banco y en la entrega.
- **Referencias cruzadas en las hojas:** las hojas son otro documento y no pueden usar `\ref`.
  Cuando cites «§N del dossier», saca N de `main.toc` con un script **después** de la última
  compilación del dossier (al añadir partes, todos los números cambian).
- Comprueba que los **recuentos** que escribes (portada, portadillas, «incluye») coinciden con
  lo que de verdad hay (nº de ejercicios, de preguntas de test, de páginas…).

### Fase 4 · Verificación (no te la saltes)
1. **Resultados:** verifica **cada** solución del dossier, las hojas y el recap
   (ejemplos resueltos del examen real, erratas, banco, simulacro, extras y claves)
   **sustituyendo el resultado escrito en la ecuación de origen**. Plantilla:
   `scripts/verify_template.py`:
   - `chk` (sympy, tolerancia 1 %) para el valor;
   - `chku` (pint) en asignaturas aplicadas: además del valor, comprueba **dimensiones y
     unidades** (kPa/Pa, rpm/rad/s, kJ/J, mm/m) — pasa magnitudes con unidad;
   - `magnitud` para el **sentido físico** (rendimientos < 1, $T>0$ K, velocidades y fuerzas en
     rangos razonables para la asignatura).
   Cada `chk` lleva en su nombre el ID del ejercicio (`"E3 …"`), que es lo que busca
   `qa_bloque.py` (D3). El resultado equivocado más probable («si te sale X…») también se
   calcula aquí. Ejecuta hasta `FALLOS: 0`; si algo falla, corrige el `.tex`, no el test. No uses
   `sympy.solve` con exponenciales (se cuelga): despeja en forma cerrada y comprueba sustituyendo.
2. **Compilación:** 0 errores, 0 overfull y **0 «Missing character»** (`scripts/build.sh`,
   3 pasadas; termina con código ≠ 0 y «BUILD: FALLA» si queda alguno, «BUILD: OK» si no).
   Problemas típicos y su solución en `references/latex_gotchas.md`.
   **Nada partido entre páginas** (`references/estilo.md`): cajas `unbreakable`, cajas largas
   divididas en dos; `python3 scripts/check_breaks.py <pdf>` debe dar «CORTES: OK» en el
   dossier, las hojas y el recap.
3. **Revisión visual página a página (obligatoria, antes de entregar):**
   `python3 scripts/review_pages.py main.pdf rev` y **mira todos los pares** `rev/p01.png`,
   `p03.png`… (a 85 dpi se lee el texto; las miniaturas de `preview.py` no bastan para esto).
   En cada página comprueba:
   - **Contenido:** números y recuentos correctos y coherentes con el resto del dossier.
   - **Títulos:** que ninguno quede huérfano al pie de página.
   - **Fórmulas:** que no estén partidas ni se toquen entre líneas.
   - **Cajas, tablas y figuras:** ninguna partida entre páginas, cajas que no se monten entre
     sí, tablas sin huecos entre palabras, leyendas que no tapen datos, lecturas de gráficas
     que caen donde deben.
   - **Página y portadillas:** que no haya páginas medio vacías ni con una sola caja suelta,
     y que las portadillas no salgan en blanco.

   Corrige, recompila y vuelve a mirar las páginas afectadas. Haz lo mismo con las hojas
   diarias; la versión B/N del dossier (si se pidió) basta con revisarla en miniaturas.

### Fase 5 · Hojas de práctica diaria (B/N)
Escribe `hojas_src.tex` a partir de `assets/hojas_template.tex` (preámbulo B/N) y genera
`hojas.tex` con `python3 scripts/make_hojas.py <tex_del_banco>[,<tex_de_lecturas>…] hojas_src.tex hojas.tex`.
Las líneas `%%E 1 2`, `%%T 1-8`, `%%PQ 1-4` y `%%L 3 4` copian del dossier los ejercicios, el
test, las preguntas de prácticas y las lecturas de gráficas, con la misma numeración.
`make_hojas.py` se detiene con un mensaje claro si una referencia no existe en el banco:
corrige la referencia (o el banco), no el script. Para cada día escribe tú:
- los **enunciados literales** de los exámenes reales (los reservados) y del boletín, con su
  tiempo objetivo;
- 1–2 ejercicios extra nuevos (X1, X2… correlativos en todas las hojas), verificados en
  `verify.py`;
- las casillas ☐ de lo que hay que escribir de memoria y la tabla de autoevaluación;
- el **repaso corto** (drill de test de 20–30 min, de esta u otra asignatura si hay plan maestro);
- **`\respuestas{n}{…}` al final de cada día**, en página aparte: resultado de cada apartado
  (también de los extra y de los exámenes reales que se mandan rehacer), valores intermedios
  clave, una línea de camino y «si te sale X, es que…» en los numéricos. Las respuestas de
  `%%E`/`%%T`/`%%L` no las copia el script: escríbelas tú desde `verify.py`.

Cada hoja es **autónoma**: ningún ejercicio usa resultados de otro día. Ordena cada hoja como
«con la teoría delante → de memoria → sin teoría» y marca el ★ mínimo viable. Sin franjas
horarias. Si no hay fechas reales, deja `\rule{2.5cm}{0.4pt}` para que el alumno las escriba.

### Fase 5b · Control de calidad (puerta de entrega)
Sigue `references/control_calidad.md` con el **nivel elegido en la entrevista**:
1. Por bloque, `qa_bloque.py` (D1–D9) y la revisión del nivel (estándar: un revisor al final
   para todo el dossier; completo: un revisor por bloque). Lista cerrada, solo lo bloqueante
   obliga, vuelta 2 solo verifica, no hay vuelta 3 (si queda un bloqueante, se para y se dice
   al usuario).
2. Con los dos PDF compilados: `python scripts/qa_checks.py <carpeta> [--visual]` hasta
   `QA AUTOMÁTICO: OK` (revisa a mano los falsos positivos y anótalos; no los silencies
   cambiando el script). Incluye `check_breaks.py` sobre dossier y hojas.
3. Fidelidad al examen (T6) una vez, con el dossier completo, y revisión visual (T8).
4. Escribe `QA_INFORME.md` en la carpeta de construcción.
No entregues «lo primero que se ve medio bien»: un dossier sin informe de QA aprobado no existe.

### Fase 5c · Entregables opcionales (solo si se han pedido)
Se generan **al final**, cuando el dossier a color ya ha pasado el control de calidad, así que
pedirlos más tarde no obliga a rehacer nada.
- **Recap final:** `recap.tex` a partir de `assets/recap_template.tex` (preámbulo de color). Un
  `\tipo{PR#}{…}{…}{pistas}` por procedimiento de `sintesis.md` §4: cómo reconocerlo,
  procedimiento condensado, DSL/lazo o modelo dibujado, caso de examen en limpio y
  comprobaciones; al final, tabla de trampas y checklist del día. 8–15 páginas; no copies el
  dossier, condénsalo. Sus números, en `verify.py`; `check_breaks.py` y revisión visual igual
  que el dossier.
- **Dossier en B/N:** `python3 scripts/make_print_version.py <carpeta_color> <carpeta_bn>`
  (copia ya `preambulo_bn.tex` y `build.sh`, omite los `hojas*.tex` y avisa de los colores que
  no ha podido convertir: revísalos a mano). Si cambias el color después, borra `bn/*.tex` y
  regenera. Compila y comprueba con `scripts/preview.py <pdf> <dir> --ink-limit 0.12`: ninguna
  página por encima del límite ni en blanco.

### Fase 6 · Entrega
- Copia los PDF a la carpeta de salida: `/mnt/user-data/outputs/` en claude.ai, y la carpeta
  del usuario en Claude Code. En claude.ai, preséntalos con `present_files`. Después de copiar,
  comprueba el nº de páginas de los archivos entregados (que sean la última versión).
- Avisa de los **límites honestos**: un solo examen real (sin estadística entre años),
  gráficas no reproducidas, prácticas sin documentación (explicadas con el proceso estándar)
  y erratas oficiales que cambian el resultado.
- Mensaje final breve: qué contiene cada archivo, el resultado del control de calidad en 3–5
  líneas (qué falló y se corrigió, qué límite queda), el primer paso del plan para hoy, la
  oferta de corregir sus ejercicios (foto o texto) con criterio de examen y, si no pidió los
  opcionales, una línea: «si quieres el recap final o la versión B/N, pídemelos».
- No narres el proceso técnico. El usuario quiere saber qué tiene y qué hacer ahora.

## Principios
- **Sustituye a la clase.** Si el estudiante tiene que abrir otra IA para entender una página
  o comprobar un ejercicio, el dossier ha fallado.
- **Enseñar entreteniendo, no hacer memorizar.** Figuras, ejemplos reales, órdenes de
  magnitud, y siempre algo que hacer después de leer.
- **El examen manda.** Si algo nunca se pregunta, va reducido y marcado como «test».
- **La justificación puntúa.** Plantillas de respuesta con cada comprobación que piden las
  soluciones oficiales: hipótesis, casos excluidos, comprobaciones finales.
- **Razonamiento visible** y **todas las ecuaciones en LaTeX**, también en el chat.
- **Honestidad sobre el material.** Señala erratas solo después de verificarlas, y di
  cuándo un resultado oficial es correcto aunque haya una errata intermedia.
- **Respeta la notación del profesor** y avisa cuando dos fuentes usen convenios distintos.
- **No dupliques contenido:** las demostraciones y los procedimientos viven en su sección y la
  teoría los referencia.
- **Cada bloque, según su arquetipo.** No metas demostraciones donde el examen pide un DSL, ni
  un procedimiento donde pide una prueba formal.
- **La persona del alumno brillante va en el chat y en el Mapa**; el dossier es sobrio y
  directo, sin relleno motivacional ni alusiones personales.
