# Fase 2 · Entrevista (después del Mapa Mental, antes de escribir LaTeX)

Objetivo: validar la estrategia y reunir el contexto que los archivos no dan. Pregunta
**en rondas cortas** (máximo 3 preguntas por ronda). Si la herramienta de opciones con
botones está disponible (`ask_user_input_v0` en claude.ai, `AskUserQuestion` en Claude Code),
úsala; si no, haz preguntas numeradas breves con opciones sugeridas.

Antes de preguntar, **deduce todo lo que puedas de los archivos** (asignatura, curso,
universidad, profesor, temario, años de examen, fechas) y **confírmalo** en vez de preguntarlo.
Nunca preguntes lo que ya está en la memoria, en la conversación o en `sintesis.md`.

## Ronda 1 · La estrategia (siempre; es el ÚNICO punto de validación)
Justo después de enseñar el Mapa Mental (ver `analisis_examenes.md` §7), propón en 4–6 líneas
tu **visión estructural** del dossier, sacada de `sintesis.md` §7:
- el núcleo por bloques con su arquetipo y sus módulos («Parte I · Cinemática: 2 procedimientos
  de lazo + DSL de cada barra + así cayó dic-24»);
- qué se reduce o va solo al test;
- el orden de los bloques según la narrativa (lo que alimenta a otro va antes).

Después pregunta:
1. **¿Validas este enfoque?** (sí · sí con cambios [texto] · no, enfócalo a… [texto]).
   Si hay cambios, actualiza `sintesis.md` y no vuelvas a pedir validación.
2. ¿Qué examen es y qué temario entra? — solo si no está claro (ofrece tu deducción:
   «parece el 1.er parcial con temas 1–4»).
3. ¿Cuándo es el examen? (fecha → nº de días de plan).

Si el usuario no contesta o dice «tú decides», sigue con tu propuesta y anótalo en `sintesis.md`.

## Ronda 2 · El estudiante (siempre)
1. ¿Cuánto tiempo puedes dedicar al día? (<1 h · 1–2 h · 2–3 h · >3 h / «lo que haga falta»)
2. ¿Qué bloques o procedimientos llevas peor? (multiselección con los de `sintesis.md`)
3. ¿Qué nota buscas? (aprobar · 7+ · matrícula) → ajusta profundidad y nº de ejercicios.

## Ronda 3 · El producto (solo lo que no se deduzca)
1. Entregables: dossier color · B/N de bajo tóner · hojas diarias · recap final
   (por defecto: los cuatro).
2. Idioma y notación (por defecto: idioma del material del examen; ecuaciones en LaTeX).
3. ¿Algo que tu profesor valore especialmente o que haya dicho que cae? (opcional)

## Preguntas de seguimiento (solo si aplica)
- Material de otra titulación o año: «¿Esto entra o lo descarto?»
- Exámenes que cubren temas fuera del temario, o al revés.
- Sin soluciones oficiales: «¿Las tienes o las genero y verifico yo?»
- Si prefiere aprender bloque a bloque antes del dossier: `modo_tutor.md`.

Cierra con un **resumen de 4–6 líneas** de lo que vas a construir (anótalo en `sintesis.md` §8)
y empieza. Tras la Ronda 1 no pidas más confirmaciones salvo ambigüedad real.
