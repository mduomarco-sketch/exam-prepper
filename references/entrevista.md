# Entrevista inicial (antes de escribir nada)

Objetivo: reunir el contexto que los archivos no dan. Pregunta **en rondas cortas**
(máximo 3 preguntas por ronda). Si la herramienta de opciones con botones está
disponible (p. ej. `ask_user_input_v0` en claude.ai, `AskUserQuestion` en Claude Code), úsala;
si no, haz preguntas numeradas breves con opciones sugeridas.

Antes de preguntar, **deduce todo lo que puedas de los archivos** (asignatura, curso,
universidad, profesor, temario, años de examen, fechas) y **confírmalo** en vez de preguntarlo.
Nunca preguntes lo que ya está en la memoria o en la conversación.

## Ronda 1 · El examen (siempre)
1. ¿Qué examen es y qué temario entra? (ofrece tu deducción: «parece el 1.er parcial con temas X–Y»)
2. ¿Cuándo es el examen? (fecha → nº de días de plan)
3. ¿Formato? (problemas / test / mixto, duración, si resta el test) — solo si no se deduce de los exámenes.

## Ronda 2 · El estudiante (siempre)
1. **Cómo estudias de verdad**: ¿cuántos días antes sueles empezar?, ¿cuántas horas reales aguantas?, ¿qué plan anterior no cumpliste y por qué? El plan se diseña para eso, no para un calendario ideal. Pregunta también por **otros exámenes cercanos** y por los días que necesita libres.
2. ¿Qué partes llevas peor? (multiselección con los bloques que has detectado)
3. ¿Qué nota buscas? (aprobar · 7+ · matrícula) → ajusta profundidad y nº de ejercicios.

## Ronda 3 · El producto (siempre)
1. Formato: no se pregunta. Siempre dossier a color + hojas diarias en B/N con respuestas.
   Pregunta en su lugar por **dossiers anteriores**: qué funcionó, qué no, qué tuvo que
   preguntar fuera.
2. Idioma y notación (por defecto: idioma del usuario; ecuaciones siempre en LaTeX).
3. ¿Algo que tu profesor valore especialmente o que haya dicho que cae? (texto libre, opcional)

## Preguntas de seguimiento (solo si aplica)
- Si hay temario de varias titulaciones (p. ej. apuntes de otro grado): «¿Esto entra o lo descarto?»
- Si los exámenes cubren temas que no están en el temario, o al revés.
- Si faltan exámenes resueltos: «¿Tienes soluciones oficiales o las genero y verifico yo?»
- Si el usuario quiere repasar en modo tutor antes del dossier (ver `modo_tutor.md`).

Cierra la entrevista con un **resumen de 4–6 líneas** de lo que vas a construir y empieza.
No pidas confirmación salvo que haya una ambigüedad real.
