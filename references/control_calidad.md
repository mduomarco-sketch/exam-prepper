# Control de calidad (puerta obligatoria antes de entregar)

El control de calidad se pasa **por bloques**, con la definición de terminado D1–D11 de
`workflow_bloques.md` y `scripts/qa_bloque.py`. Las pruebas T1–T8 de abajo describen *qué* se
mira (D3 = T1, D9 = T2, D1–D8 = T3 ampliada, D11 = T4, D10 = T5 con lista cerrada, T6 una vez
al final, T8 al final). T7 (rúbrica) no es puerta: lo que medía está en D4–D8; úsala solo si
sobra presupuesto. Máximo **2 vueltas** de corrección y **0 bloqueantes** (`workflow_bloques.md` §4).

## 0. Nivel de control de calidad (se elige en la Ronda 1 de la entrevista)

| | **Estándar** (por defecto si no contesta) | **Completo** |
|---|---|---|
| Por bloque | D1–D9 con `qa_bloque.py` (script) | D1–D9 + **revisor por bloque** (D10 novato + D11 a ciegas) antes de pasar al siguiente |
| Al final | **Un** revisor independiente para todo el dossier: D10 + D11 con la misma lista cerrada, por bloques, y T6 fidelidad. Deja `qa/Bn_D10.md` y `qa/Bn_D11.md` de **cada** bloque (así `qa_bloque.py` los cierra igual) | T6 fidelidad con el dossier completo |
| Siempre | `qa_checks.py`, `check_breaks.py`, T8 visual, `QA_INFORME.md` | igual |
| Tope orientativo | ≈ 300 k por bloque + 200 k final (≈ 1,5 M con 5 bloques) | ≈ 400 k por bloque (≈ 2 M con 5 bloques) |

El tope es el presupuesto acordado: si se alcanza sin cerrar, **se para y se informa** (no se
sigue gastando). En la entrevista da la cifra para el nº de bloques de esta asignatura.

Ningún dossier se entrega por «verse bien». Pasa **todas** las pruebas de abajo; lo que falla se
corrige o se rehace, y se vuelve a pasar la prueba fallida **y** las que dependan de ella.
El resultado se apunta en `QA_INFORME.md` dentro de la carpeta de construcción (no es un
entregable; al usuario se le resume en 3–5 líneas al entregar).

Regla de oro: **quien escribe no se aprueba a sí mismo.** Las pruebas T4–T7 las hace un revisor
independiente (subagente nuevo, sin el contexto de la construcción), al que se le dan solo los
PDF, la carpeta de material y este archivo, nunca tu opinión sobre el resultado.

## Pruebas automáticas (script)
`python scripts/qa_checks.py <carpeta_construcción> [--visual]` → debe acabar en `QA AUTOMÁTICO: OK`.

| # | Prueba | Pasa si |
|---|---|---|
| T1 | Números | `verify.py` → `FALLOS: 0`, y cubre todos los E#, extras, simulacro y cada valor de las claves. |
| T2 | Compilación y cortes | 0 errores, 0 overfull, 0 «Missing character» en dossier y hojas; `check_breaks.py` → «CORTES: OK» en los dos PDF (nada partido entre páginas). |
| T3 | Estructura (qa_checks) | a) cada hoja diaria tiene su bloque de respuestas; b) ninguna referencia a resultados de otro día/hoja; c) ningún párrafo > 110 palabras en teoría; d) ninguna cadena de > 3 igualdades en línea dentro de un párrafo; e) densidad visual: en asignaturas visuales ≥ 1 figura por cada 1,5 páginas de teoría; f) cada sección de teoría tiene su «Ahora tú»; g) no hay franjas «mañana/tarde/noche» en el plan ni en las hojas; h) dossier de 30–45 páginas (justifica por escrito si se sale). |

## Pruebas con revisor independiente

### T4 · Resolutor a ciegas (ejercicios)
Un subagente recibe **solo las hojas de práctica sin la clave** y el dossier. Resuelve cada
ejercicio propio (no los exámenes oficiales) y devuelve, por ejercicio: resultado, datos que
echó en falta, ambigüedades, y si necesitó algo que el dossier no explica.
**Pasa si:** todos son resolubles con los datos dados; sus resultados coinciden con la clave
(tolerancia 1 %); 0 ejercicios dependen de otro día. Cada discrepancia se investiga: o está mal
la clave, o el enunciado es ambiguo. Las dos cosas se corrigen.

### T5 · Estudiante novato (comprensión)
Un subagente hace de estudiante que **no ha ido a clase**. Lee el dossier por capítulos y anota
cada pregunta que tendría que hacerle a un profesor o a una IA: término sin definir, paso sin
origen, «¿para qué sirve esto?», figura que no se entiende, salto de dificultad, frase
telegráfica. Usa como guía la tabla «Lo que el dossier debe responder» de
`criterios_pedagogicos.md`.
**Pasa si:** 0 bloqueantes según la lista cerrada de `workflow_bloques.md` §4. Cada duda se
resuelve **en el dossier** (no en el chat).

### T6 · Fidelidad al examen
El revisor compara con los exámenes reales y el README de la carpeta: formato de respuesta
(abierta, a–d con plantilla, test con penalización, pregunta de desarrollo), pesos, tipos de
problema por posición, estilo de las preguntas de test del profesor (longitud de las opciones,
«indique la falsa», distractores plausibles), notación.
**Pasa si:** el simulacro podría confundirse con un examen real; el reparto de páginas y de
ejercicios sigue al reparto de la nota (± 10 puntos porcentuales); todo tema que entra está
cubierto; nada del temario excluido ocupa espacio.

### T7 · Crítica con rúbrica
El revisor puntúa de 0 a 2 cada criterio y **cita la página** de cada fallo:

| Criterio | 0 | 2 |
|---|---|---|
| C1 Método propio de la asignatura | plantilla genérica | el diseño sigue a cómo se aprende y se examina esta asignatura |
| C2 Comprobar es fácil | claves ausentes o solo resultado final | clave por hoja con intermedios y «si te sale X…» |
| C3 Visual | paredes de texto | cada concepto con su figura; gráficas leídas en su tema |
| C4 Teoría con acciones | leer y memorizar | leo → hago → recuerdo; «Ahora tú» útil en cada bloque |
| C5 Plan honesto | calendario ideal | fechas reales, ★ mínimo viable, días libres, colchón |
| Claridad | hay que releer; jerga del proceso | se entiende a la primera; habla al estudiante |
| Interés | árido | ejemplos reales, órdenes de magnitud, se deja leer |

**Pasa si:** ningún criterio con 0 y total ≥ 11/14. Además el revisor nombra las **3 páginas más
flojas**; se rehacen aunque el total apruebe.

### T8 · Revisión visual página a página
La de siempre (`review_pages.py`, todas las páginas a 85 dpi) en dossier **y** hojas: títulos
huérfanos, fórmulas partidas, cajas solapadas, figuras ilegibles o sin anotar, páginas medio
vacías. En las hojas: que se lean impresas en B/N (figuras con contraste, sin fondos oscuros).

## Ciclo de corrección
1. Por bloque: D1–D9 (`qa_bloque.py`) hasta OK; en nivel completo, revisor D10 + D11 del bloque.
2. Dossier y hojas completos: T1–T3 (`qa_checks.py`) hasta OK.
3. Revisores independientes **de uno en uno** (no en paralelo): en nivel estándar, el revisor
   final D10 + D11; en los dos niveles, T6 fidelidad.
4. Agrupa los fallos, corrige en los `.tex`, recompila, repite T1–T3. La vuelta 2 solo comprueba
   que los bloqueantes listados están resueltos (no busca nuevos). No hay vuelta 3: si queda un
   bloqueante, dile al usuario exactamente qué no se ha conseguido.
5. T8 al final, sobre los PDF que se van a entregar.

## Formato de `QA_INFORME.md`
```
# QA · <asignatura> · <fecha>
| Prueba | Vuelta 1 | Vuelta 2 | Estado |
| T1 números | 3 fallos | 0 | OK |
...
## Fallos encontrados y qué se cambió
- [T5 cap.2] «no se dice de dónde sale …» → añadida deducción en §2.3 (p. 14)
## Límites que quedan (se le dicen al usuario)
```
No escribas «OK» en una prueba que no has ejecutado. Si una prueba no se puede pasar (p. ej. no
hay exámenes reales para T6), se anota como «no aplicable: motivo» y se avisa en la entrega.
