# Estructura del dossier: esqueleto fijo + núcleo modular

La estructura **la dictan `sintesis.md` (qué) y `DISEÑO.md` (cómo)**, no un molde. Hay un
**esqueleto fijo** (lo que todo alumno necesita y lo que los scripts esperan) y un **núcleo** que
se compone, bloque a bloque, con los módulos del arquetipo de cada bloque. Extensión
orientativa: 30–45 páginas (puede crecer si C0 lo exige). Si algo no se pregunta nunca, va
reducido y marcado «test». Los criterios de `criterios_pedagogicos.md` mandan sobre estas tablas.

## 1. Esqueleto fijo (siempre, en este orden)

| Sección | Contenido |
|---|---|
| **Portada** | `\portada{…}` con pastillas de bloques, «basado en», «incluye» y cuenta atrás. Sin `[ ]` ni `\\[..]` en sus argumentos. |
| **Índice** | tocdepth 2, `\footnotesize` (una página). |
| **Radiografía del examen** | Formato (cajas problemas / test con penalización) · frase literal de cabecera y por qué importa · gráfico de barras puntos por bloque y año · tabla P1…Pn con lo que piden siempre · ranking ★ · reparto del tiempo. |
| **Mapa de la asignatura** | Una página con `\begin{mapa}{…}`: la narrativa de `sintesis.md` §1 — raíz, bloques (con peso), ideas clave y enlaces «alimenta a». Es el Mapa Mental validado en la entrevista. |
| **Cómo usar este dossier + plan** | `\clearpage` antes. Media página con el **método de estudio de esta asignatura** (C1). Plan con los días reales de estudio (C5): por día, **lista ordenada de tareas con su tiempo**, ★ mínimo viable, **sin franjas mañana/tarde/noche**; días libres y colchón señalados; referencias exactas a §, PR#/D#, E#, T#, G#/L# y exámenes reales. Más peso a los puntos débiles (`\pill[coral]{punto débil}`). Orden de los bloques = narrativa. Simulacro y, después, ficha de fallos. Último día: formulario (+ recap si se pidió). |
| *— núcleo modular (§2) —* | |
| **Errores comunes** | Por bloque, `\err{mal}{bien}` + tabla en blanco «Tu tabla de errores». |
| **Erratas** | `\clearpage`. Dónde · Qué pone · Qué es correcto. (Omite la sección si no hay.) |
| **Banco de ejercicios** | ~12 problemas con formato de examen (`\begin{ejer}{E7 · …}` + pastilla «formato P2 · 3 pt») + ~20 test de 4 opciones (`\tq`, una por línea) + lecturas de gráficas L# (`\lect`) si hay fichas. Qué exámenes reales rehacer (los reservados no aparecen aquí: van a las hojas). |
| **Simulacro** | `\clearpage`. Cabecera tipo examen (duración, instrucciones literales); 3–4 problemas nuevos con los pesos reales y alguna variante que no haya salido. |
| **Soluciones** | `\clearpage`. `solucion` + `pasos` numerados (una ecuación por paso, con DSL/lazo dibujado si el examen lo exige), valores intermedios y «si te sale X, es que…»; test explicando **por qué cada opción** es correcta o no; lecturas L#; caja de autocorrección. |
| **Formulario de última hora** | Una página: 2 columnas de `resumen` (separando «de memoria» de «se deduce») + caja **«No hagas / Recuerda»** + checklist ✔ del día del examen. |

## 2. Núcleo modular: una parte (`\parte`) por bloque de `sintesis.md` §3

Cada parte es un bloque del workflow (`workflow_bloques.md`), con su contrato. Lleva siempre:
- **«Así cayó en el examen»** (`examen`) en cuanto se haya explicado lo necesario: **un**
  ejemplo resuelto por pasos numerados (una ecuación por línea, el porqué de cada paso,
  figura) **o** el enunciado real + `\pistas{modelo}{ecuación}{primer valor}` para intentarlo.
  Nunca la solución en párrafo. Es el peldaño «resuelto» de la escalera; los reservados no
  aparecen.
- **«Ahora tú»** (`ahoratu`) al final de cada tramo de 1–2 páginas, resoluble con lo recién
  leído.
- **Cada término nuevo** con `\termino{}` (definición llana + un ejemplo que lo es + uno que
  no), una línea «para qué sirve / cómo cae», una caja «parecen lo mismo y no lo son» cuando
  haya confusiones previsibles, y **figura por concepto** en asignaturas visuales.

Después, los módulos del arquetipo del bloque:

| Arquetipo del bloque | Módulos (en este orden) |
|---|---|
| **Lazos vectoriales / DSL** (MyM, Resistencia, Estática) | `procedimiento` por problema-tipo (pasos + `\comprueba`) · `dsl` con el lazo y el DSL de cada sólido (TikZ: `cuerpo`, `apoyo`, `fuerza`, `vec`, `cota`) · `examen` · `trampa` (convenios de signo, pares olvidados) · tabla «qué cambia si…» (manivela-corredera vs cuadrilátero…) |
| **Modelado físico / balances** (Termodinámica, Fluidos, Transmisión de calor) | `modelo` (`\mparte{Sistema}`, `{Hipótesis}`, `{Ecuación}`, `{Validez}`) por dispositivo o proceso · `procedimiento` de resolución · diagramas $p$–$v$/$T$–$s$ en TikZ/pgfplots · `examen` · `trampa` (signos de $Q$ y $W$, unidades) · tabla «palabra del enunciado → qué implica» |
| **Lectura de diagramas / catálogos** (Materiales, Máquinas térmicas, Elementos de máquinas) | `ficha` G# por tipo de gráfica con la lectura dibujada (`\anotada`, ver `graficas.md`) · `abaco` para tablas y catálogos sin figura (`\leido{valor}{fuente}`) · `procedimiento` · tabla comparativa · `examen` · lecturas L# |
| **Diseño iterativo / dimensionado** | `procedimiento` con el bucle explícito (suponer → calcular → comprobar → corregir) · tabla de criterios/coeficientes · `examen` |
| **Teórico-demostrativo** (*fallback*: Matemáticas, Física teórica) | `defi` · `teo` · `plantilla` · `examen` · `trampa` · `truco` · diagramas de decisión TikZ; las demostraciones van a la Parte de «Para clavar el examen» (abajo) |
| **Respuesta breve / conceptual** | `defi` exactas · tablas comparativas · listas de «palabras que puntúan» · test |

**«Para clavar el examen»** se adapta a lo que pide el examen:
- asignaturas teóricas → **Demostraciones** D1…Dn (tabla índice, `demo`, «tapa y reescribe»);
- asignaturas aplicadas → **Procedimientos, diagramas y modelos** PR1…PRn: tabla índice
  (PR# · problema-tipo · dónde cayó · tiempo objetivo), cada uno en `procedimiento`/`dsl`/`modelo`,
  con «cómo practicarlo: tapa la resolución y rehaz el DSL/lazo desde cero»;
- mixtas → las dos listas, cada una con lo que de verdad se pregunta.

Numeración coherente en todo el flujo: **PR#** (procedimientos), **D#** (demostraciones),
**E#** (banco), **T#** (test), **G#** (fichas de gráficas), **L#** (lecturas), **X#** (extra de
las hojas). El plan, las hojas, `verify.py` y los contratos las citan igual.

## 3. Entregables
**Siempre:**
1. `Dossier_<examen>_<asignatura>.pdf` (color, para pantalla).
2. `Hojas_practica_diaria_<asignatura>.pdf` (`assets/hojas_template.tex`, B/N, imprimible):
   portadilla «cómo usar» + tabla de días; una hoja por día con cabecera (día, fecha, tema, horas,
   objetivo). Orden de cada hoja: A · de memoria (procedimientos PR#, DSL/lazos que dibujar,
   demostraciones D#, «dibuja tú», con ☐) → B · exámenes reales **reservados** con **enunciado
   literal** y tiempo objetivo → B2 · lecturas de gráficas del día (`%%L`) → C · ejercicios del
   dossier → D · test del día → E · extra (X1, X2…) → R · repaso corto (drill de test) →
   autoevaluación → **`\respuestas`** en página aparte (resultados, intermedios, «si te sale
   X…»). ★ en el mínimo viable. Ningún ejercicio depende de otro día. El día del simulacro
   incluye hora de inicio/fin, nota estimada y, al final, la **ficha de fallos** en blanco.

**Opcionales (solo si se pidieron en la entrevista o después):**
3. `Recap_final_<asignatura>.pdf` (`assets/recap_template.tex`, 8–15 págs., para la última tarde):
   un problema-tipo por página con «cómo reconocerlo» (pistas del enunciado), el procedimiento
   condensado, el DSL/lazo o modelo dibujado, un caso resuelto de examen en limpio y las
   comprobaciones; al final, las trampas en una tabla y el checklist del día. No repite el
   dossier: es la versión para repasar en 2 horas.
4. `Dossier_<…>_IMPRIMIBLE_BN.pdf` (`scripts/make_print_version.py`, tinta ≤ 12 %/página).
