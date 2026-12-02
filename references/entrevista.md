# Fase 2 · Entrevista (después del Mapa Mental, antes de escribir LaTeX)

Objetivo: validar la estrategia y reunir el contexto que los archivos no dan. Pregunta
**en rondas cortas** (máximo 3 preguntas por ronda; 4 solo si en la Ronda 1 hay que preguntar
por instalar LaTeX). Si la herramienta de opciones con botones está disponible
(`ask_user_input_v0` en claude.ai, `AskUserQuestion` en Claude Code), úsala; si no, haz
preguntas numeradas breves con opciones sugeridas.

Antes de preguntar, **deduce todo lo que puedas de los archivos** (asignatura, curso,
universidad, profesor, temario, años de examen, fechas) y **confírmalo** en vez de preguntarlo.
Nunca preguntes lo que ya está en la memoria, en la conversación, en `sintesis.md` o en
`preferencias.md` / `README.md` / `INSTRUCCIONES_DOSSIER.md` de la carpeta.

## Ronda 1 · La estrategia y el coste (siempre; es el ÚNICO punto de validación)
Justo después de enseñar el Mapa Mental (ver `analisis_examenes.md` §7), propón en 4–6 líneas
tu **visión estructural** del dossier, sacada de `sintesis.md` §7:
- el examen y el temario que has deducido («1.er parcial, temas 1–4»);
- el núcleo por bloques con su arquetipo y sus módulos («Parte I · Cinemática: 2 procedimientos
  de lazo + DSL de cada barra + así cayó dic-24»);
- qué se reduce o va solo al test;
- el orden de los bloques según la narrativa (lo que alimenta a otro va antes).

Después pregunta:
1. **¿Validas este enfoque?** (sí · sí con cambios [texto] · no, enfócalo a… [texto]).
   Si hay cambios (también en examen o temario), actualiza `sintesis.md` y no vuelvas a pedir
   validación.
2. **¿Cuándo es el examen?** (fecha → nº de días de plan).
3. **¿Qué nivel de control de calidad quieres?** Da el coste orientativo de esta asignatura
   (nº de bloques × tope por bloque, ver `control_calidad.md` §0):
   - **Estándar**: pruebas automáticas en cada bloque y un revisor independiente al final
     para todo el dossier. Más barato (≈ 1,5 M tokens para 5 bloques).
   - **Completo**: además, un revisor independiente por bloque (novato + resolución a ciegas)
     antes de pasar al siguiente. Más seguro y más caro (≈ 2 M tokens para 5 bloques).

   El tope del nivel elegido es el presupuesto: si se alcanza sin cerrar, se para y se avisa.
4. *(Solo si no hay LaTeX)* ¿Lo instalo ahora en segundo plano? (~20 min)

Si el usuario no contesta o dice «tú decides»: sigue con tu propuesta y nivel **estándar**, y
anótalo en `sintesis.md` §8.

## Ronda 2 · El estudiante (siempre)
1. **Cómo estudias de verdad**: ¿cuántos días antes sueles empezar?, ¿cuántas horas reales
   aguantas al día?, ¿qué plan anterior no cumpliste y por qué? El plan se diseña para eso, no
   para un calendario ideal. Pregunta también por **otros exámenes cercanos** y por los días
   que necesita libres.
2. ¿Qué bloques o procedimientos llevas peor? (multiselección con los de `sintesis.md`)
3. ¿Qué nota buscas? (aprobar · 7+ · matrícula) → ajusta profundidad y nº de ejercicios.

El nivel de partida solo decide dónde va más práctica y más avisos; **no** quita teoría (C0).

## Ronda 3 · El producto (siempre, salvo lo que ya diga `preferencias.md`)
1. **Una sola pregunta de opción múltiple:** «Además del dossier a color y las hojas diarias
   (que van siempre), ¿quieres…?»
   - ☐ **Recap final**: resumen de 8–15 páginas, un problema-tipo por página, para repasar la
     tarde antes del examen.
   - ☐ **Dossier en B/N**: el mismo dossier con poco tóner, para imprimirlo.
   - ☐ Nada más.

   Si no contesta: **ninguno**. Dile que puede pedirlos al final sin rehacer nada.
2. ¿Algo que tu profesor valore especialmente o que haya dicho que cae? Y, si ha usado
   dossiers anteriores: ¿qué funcionó, qué no, qué tuvo que preguntar fuera? (texto libre,
   opcional)
3. Idioma y notación — **solo si no se deduce** (por defecto: idioma del usuario; ecuaciones
   siempre en LaTeX).

## Preguntas de seguimiento (solo si aplica)
- Material de otra titulación o año: «¿Esto entra o lo descarto?»
- Exámenes que cubren temas fuera del temario, o al revés.
- Sin soluciones oficiales: «¿Las tienes o las genero y verifico yo?»
- Si prefiere aprender bloque a bloque antes del dossier: `modo_tutor.md`.

## `preferencias.md` (opcional, en la carpeta de la asignatura o en una superior)
Si el usuario quiere que no se le pregunte siempre lo mismo, puede dejar un archivo así;
lo que diga manda y no se pregunta:
```
nivel_qa: estándar        # estándar | completo
opcionales: recap         # recap, bn | ninguno
idioma: español
```

Cierra con un **resumen de 4–6 líneas** de lo que vas a construir (anótalo en `sintesis.md` §8)
y empieza. Tras la Ronda 1 no pidas más confirmaciones salvo ambigüedad real.
