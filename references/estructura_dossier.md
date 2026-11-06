# Estructura del dossier: esqueleto fijo + núcleo modular

La estructura **la dicta `sintesis.md`**, no un molde. Hay un **esqueleto fijo** (lo que todo
alumno necesita y lo que los scripts esperan) y un **núcleo** que se compone, bloque a bloque,
con los módulos del arquetipo de cada bloque. Extensión orientativa: 30–45 páginas. Si algo
no se pregunta nunca, va reducido y marcado «test».

## 1. Esqueleto fijo (siempre, en este orden)

| Sección | Contenido |
|---|---|
| **Portada** | `\portada{…}` con pastillas de bloques, «basado en», «incluye» y cuenta atrás. Sin `[ ]` ni `\\[..]` en sus argumentos. |
| **Índice** | tocdepth 2, `\footnotesize` (una página). |
| **Radiografía del examen** | Formato (cajas problemas / test con penalización) · frase literal de cabecera y por qué importa · gráfico de barras puntos por bloque y año · tabla P1…Pn con lo que piden siempre · ranking ★ · reparto del tiempo. |
| **Mapa de la asignatura** | Una página con `\begin{mapa}{…}`: la narrativa de `sintesis.md` §1 — raíz, bloques (con peso), ideas clave y enlaces «alimenta a». Es el Mapa Mental validado en la entrevista. |
| **Plan de estudio** | `\clearpage` antes. Tabla día a día (mañana/tarde/noche, horas) con referencias exactas a §, PR#/D#, E#, T# y exámenes reales. Más peso a los puntos débiles (`\pill[coral]{punto débil}`). Orden de los bloques = narrativa. Penúltimo día: simulacro. Último: formulario + recap. |
| *— núcleo modular (§2) —* | |
| **Errores comunes** | Por bloque, `\err{mal}{bien}` + tabla en blanco «Tu tabla de errores». |
| **Erratas** | `\clearpage`. Dónde · Qué pone · Qué es correcto. (Omite la sección si no hay.) |
| **Banco de ejercicios** | ~12 problemas con formato de examen (`\begin{ejer}{E7 · …}` + pastilla «formato P2 · 3 pt») + ~20 test de 4 opciones (`\tq`, una por línea). Qué exámenes reales rehacer. |
| **Simulacro** | `\clearpage`. Cabecera tipo examen; 3–4 problemas nuevos con los pesos reales y alguna variante que no haya salido. |
| **Soluciones** | `\clearpage`. `sol` completas (con DSL/lazo dibujado si el examen lo exige), test con una línea de por qué, caja de autocorrección. |
| **Formulario de última hora** | Una página: 2 columnas de `resumen` + checklist ✔ del día del examen. |

## 2. Núcleo modular: una parte (`\parte`) por gran bloque de `sintesis.md` §3

Cada parte empieza por **«así cayó en el examen»** (`examen`, resolución modelo completa de
un examen real) o lo incluye en cuanto se haya explicado lo necesario. Después, los módulos
del arquetipo del bloque:

| Arquetipo del bloque | Módulos (en este orden) |
|---|---|
| **Lazos vectoriales / DSL** (MyM, Resistencia, Estática) | `procedimiento` por problema-tipo (pasos + `\comprueba`) · `dsl` con el lazo y el DSL de cada sólido (TikZ: `cuerpo`, `apoyo`, `fuerza`, `vec`, `cota`) · `examen` · `trampa` (convenios de signo, pares olvidados) · tabla «qué cambia si…» (manivela-corredera vs cuadrilátero…) |
| **Modelado físico / balances** (Termodinámica, Fluidos, Transmisión de calor) | `modelo` (`\mparte{Sistema}`, `{Hipótesis}`, `{Ecuación}`, `{Validez}`) por dispositivo o proceso · `procedimiento` de resolución · diagramas $p$–$v$/$T$–$s$ en TikZ/pgfplots · `examen` · `trampa` (signos de $Q$ y $W$, unidades) |
| **Lectura de diagramas / catálogos** (Materiales, Máquinas térmicas, Elementos de máquinas) | `abaco` por diagrama (cómo se entra, cómo se sale, `\leido{valor}{fuente}`) · `procedimiento` · tabla comparativa · `examen`. Si el diagrama no se puede reproducir, da el valor leído y remite a la figura original. |
| **Diseño iterativo / dimensionado** | `procedimiento` con el bucle explícito (suponer → calcular → comprobar → corregir) · tabla de criterios/coeficientes · `examen` |
| **Teórico-demostrativo** (*fallback*: Matemáticas, Física teórica) | `defi` · `teo` · `plantilla` · `examen` · `trampa` · `truco` · diagramas de decisión TikZ; las demostraciones van a la Parte de «Para clavar el examen» (abajo) |
| **Respuesta breve / conceptual** | `defi` exactas · tablas comparativas · listas de «palabras que puntúan» · test |

**«Para clavar el examen»** (la antigua Parte III) se adapta a lo que pide el examen:
- asignaturas teóricas → **Demostraciones** D1…Dn (tabla índice, `demo`, «tapa y reescribe»);
- asignaturas aplicadas → **Procedimientos, diagramas y modelos** PR1…PRn: tabla índice
  (PR# · problema-tipo · dónde cayó · tiempo objetivo), cada uno en `procedimiento`/`dsl`/`modelo`,
  con «cómo practicarlo: tapa la resolución y rehaz el DSL/lazo desde cero»;
- mixtas → las dos listas, cada una con lo que de verdad se pregunta.

Numeración coherente en todo el flujo: **PR#** (procedimientos), **D#** (demostraciones),
**E#** (banco), **T#** (test), **X#** (extra de las hojas). El plan y las hojas las citan igual.

## 3. Entregables
1. `Dossier_<examen>_<asignatura>.pdf` (color).
2. `Dossier_<…>_IMPRIMIBLE_BN.pdf` (`scripts/make_print_version.py`, tinta ≤ 12 %/página).
3. `Hojas_practica_diaria_<asignatura>.pdf` (`assets/hojas_template.tex`, B/N, **sin soluciones**):
   portadilla «cómo usar» + tabla de días; una hoja por día con cabecera (día, fecha, tema, horas,
   objetivo), A · de memoria (procedimientos PR#, DSL/lazos que dibujar o demostraciones D#,
   con ☐), B · exámenes reales con **enunciado literal** y tiempo objetivo, C · ejercicios del
   dossier, D · test del día, E · extra (X1, X2…), autoevaluación. **Última página: clave de los
   extra** (`\clavextra`).
4. `Recap_final_<asignatura>.pdf` (`assets/recap_template.tex`, 8–15 págs., para la última tarde):
   un problema-tipo por página con «cómo reconocerlo» (pistas del enunciado), el procedimiento
   condensado, el DSL/lazo o modelo dibujado, un caso resuelto de examen en limpio y las
   comprobaciones; al final, las trampas en una tabla y el checklist del día. No repite el
   dossier: es la versión para repasar en 2 horas.
