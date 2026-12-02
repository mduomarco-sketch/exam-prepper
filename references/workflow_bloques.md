# Workflow por bloques · qué se hace, en qué orden y qué significa «terminado»

Es el proceso obligatorio de la skill (desde el 2 dic 2026). Los criterios de contenido están
en `criterios_pedagogicos.md`; aquí está el **cómo** y la definición de terminado. El nivel de
control de calidad (estándar o completo, `control_calidad.md` §0) solo cambia **cuándo** se
cierran D10 y D11; el resto es igual.

## 1. Por qué existe (primer intento: un dossier entero, ≈1,7 M de tokens, sin aprobar)

| Fallo | Evidencia | Regla que lo corrige |
|---|---|---|
| Se construyó el dossier entero (57 p., 13 500 líneas de LaTeX) y **se revisó solo al final** | 3 revisores encontraron ~60 hallazgos repartidos por todo el documento; corregirlos era rehacerlo | Se trabaja **por bloques** de 8–15 páginas; un bloque no empieza hasta que el anterior está cerrado |
| «Terminado» lo decidía el propio constructor con pruebas que no miden lo importante | `qa_checks.py` dio «OK» con 12 páginas de texto sin figura, sin el problema tipo difícil resuelto y sin exámenes reservados | Definición de terminado **binaria y comprobable por script**, por bloque (§3) |
| No había lista de qué tenía que contener cada bloque | Faltaban tipos de problema (prensa 2021, simbólico 2022, inverso 2020); se usaron en teoría los 7 exámenes que debían reservarse | **Contrato de bloque** escrito antes de redactar (§2), con matriz de cobertura |
| Revisión abierta («busca dudas») sin límite | 25 correcciones + 11 menores + 10 de fidelidad; un revisor siempre encuentra más: no converge | Revisión con **lista cerrada de comprobaciones**; solo lo *bloqueante* obliga; 2 vueltas máximo (§4) |
| Revisores caros | Leer 57 p. + originales como imagen: 215–455 k tokens cada uno | Revisan **un bloque**, sobre texto extraído + solo las páginas con figura |
| Un agente con todo en la cabeza | 700 k tokens de contexto; 40 scripts `fix_*.py` para parchear su propio texto | Un agente **por bloque**, que arranca limpio leyendo el contrato |
| Alcance inflado en la misma pasada | 9 drills + banco de 85 preguntas + 5 hojas antes de tener la teoría validada | Hojas y drills son **bloques propios**, después de la teoría |
| Reglas cambiadas a mitad (contenido completo, delegación, progreso) | Rehacer partes ya escritas | Las reglas están ya fijadas aquí; no se cambian dentro de un bloque |

Lo que sí funcionó y se conserva: los números (0 errores en tres revisiones independientes),
la fidelidad de las preguntas reales (60/60 claves), y la radiografía del examen.

## 2. Unidad de trabajo: el bloque y su contrato

Cada dossier se divide en 4–6 bloques, cada uno = una posición de examen o un tema: son los
bloques de `sintesis.md` §3, concretados en `DISEÑO.md` (Fase 2b). El contrato copia del diseño
la cobertura, las figuras, la escalera y los «Ahora tú»; no se inventa aparte.
Antes de redactar, el agente principal escribe `exam-prepper-build/contratos/Bn.json` (formato en
la cabecera de `scripts/qa_bloque.py` de la skill) con:

1. **Cobertura:** tabla con *cada* tipo de pregunta de examen del tema (de la radiografía) y
   *cada* título de diapositiva del tema → sección donde se explica, o «no entra» con motivo.
2. **Términos y símbolos** que se introducen (lista cerrada; cada uno se define con `\termino{}`).
   Cada ejercicio lleva su identificador con `\ejid{ID}`; toda solución va en
   `\begin{solucion}\begin{pasos}\paso … \end{pasos}\end{solucion}`.
3. **Escalera por tipo de problema:** qué examen es el *resuelto por pasos*, cuál el *con
   huecos*, cuál el *solo con respuesta*, y cuáles quedan **reservados** (no aparecen en el
   dossier; van a la parte C de las hojas).
4. **Figuras:** lista numerada (una por concepto principal), con origen (diapositiva / TikZ).
5. **«Ahora tú»:** lista, uno por cada ≤ 2 páginas, cada uno resoluble con lo ya leído.
6. **Presupuesto:** páginas previstas y tokens máximos (§5).

El contrato lo valida la sesión principal en 5 minutos antes de gastar en redacción.

## 3. Definición de «bloque terminado» (todo binario; lo comprueba `qa_bloque.py`)

| # | Objetivo | Cómo se comprueba | Pasa si |
|---|---|---|---|
| D1 | Cobertura completa | filas del contrato sin sección asignada | 0 |
| D2 | Términos definidos | cada término del contrato tiene su `\termino{}` antes del primer uso | 100 % |
| D3 | Números verificados | `verify.py` cubre cada ID de ejercicio del contrato | 0 fallos, 0 IDs sin cubrir |
| D4 | Escalera completa | por tipo: resuelto + huecos + solo presentes; IDs reservados **ausentes** del dossier | sí en todos |
| D5 | Soluciones por pasos | toda solución en entorno `pasos`; ≤ 1 ecuación por paso; numeración = apartados del enunciado | 0 excepciones |
| D6 | Visual por página | cada página de teoría tiene ≥ 1 figura; ningún párrafo > 110 palabras; todas las figuras del contrato existen | 0 páginas sin figura |
| D7 | Acción | distancia máxima entre «Ahora tú» | ≤ 2 páginas |
| D8 | Sin «se da por sabido» | búsqueda de «como ya sabes», «recuerda que», «visto en clase» y similares | 0 |
| D9 | Compila limpio | errores, overfull, caracteres perdidos | 0 |
| D10 | Lectura de novato | revisor independiente, lista cerrada (§4) | 0 bloqueantes |
| D11 | Resolución a ciegas | revisor que recibe **solo enunciados** (la clave va en otro PDF que no se le da) | 0 discrepancias, 0 irresolubles |

Bloque de hojas/drills: D3, D5, D9, D11 y además: respuestas al final de cada hoja; ninguna
pregunta revela la respuesta de otra; los tiempos de cada hoja **suman** lo que dice la
cabecera (± 10 %); lo «real» es literal respecto al original (muestreo de 10 ítems, 0 diferencias).

**Dossier terminado** = todos sus bloques terminados + una pasada de fidelidad al examen
(formato, pesos, penalización, material: cada afirmación con su fuente o «no consta») +
PDF final mirado entero una vez. Extensión orientativa 30–45 páginas; si C0 (completo desde
cero) obliga a más, crece y se justifica en `QA_INFORME.md`.

## 4. Revisión que converge

- **Lista cerrada del novato (D10)**, por sección, respuesta sí/no con página:
  1. ¿Hay algún término o símbolo usado antes de definirse?
  2. ¿Alguna fórmula aparece sin decir de dónde sale?
  3. ¿Algún paso de un resuelto no se puede reproducir con lo anterior?
  4. ¿Algún «Ahora tú» o ejercicio no se puede hacer con lo ya leído?
  5. ¿Alguna figura no se entiende o no corresponde al texto?
  6. ¿Se dice cuándo se usa cada procedimiento y cuándo no?
- Un «sí» en 3 o 4 es **bloqueante**: hay que arreglarlo. Los demás son **menores**: se arreglan
  en la misma vuelta si cuestan una línea; si no, se anotan en `QA_INFORME.md` y no se persiguen.
- **Nivel estándar:** D10 y D11 no se revisan bloque a bloque; un único revisor, al final,
  pasa la misma lista cerrada **bloque por bloque** y deja `qa/Bn_D10.md` y `qa/Bn_D11.md` de
  cada uno. Un bloque se da por terminado para empezar el siguiente con D1–D9.
- **Nivel completo:** D10 y D11 se cierran en cada bloque antes de empezar el siguiente.
- **Vuelta 2:** el revisor solo comprueba que los bloqueantes listados están resueltos; no
  busca nuevos. Si tras la vuelta 2 queda algún bloqueante, el bloque se para y se avisa al
  estudiante con el motivo. No hay vuelta 3.
- Los revisores leen el texto extraído (`pdftotext`) y miran como imagen solo las páginas con
  figura. Dejan su informe en `exam-prepper-build/qa/Bn_Dxx.md`.

## 5. Presupuesto y reparto

| Paso (por bloque) | Quién | Tope de tokens |
|---|---|---|
| Contrato | principal | 40 k |
| Números (`verify.py`) | principal | 60 k |
| Redacción + figuras + compilar | Opus 5.5 medio, con el contrato y los números | 150 k |
| `qa_bloque.py` y arreglos mecánicos | Opus 5.5 medio | 40 k |
| D10 + D11 | 1 revisor (Opus 5.5 medio) | 80 k |
| Vuelta 2 | Opus 5.5 medio | 60 k |

Nivel completo: ≈ 400 k por bloque como máximo; un dossier de 5 bloques ≈ 2 M.
Nivel estándar: sin las dos últimas filas por bloque (≈ 300 k por bloque) + ≈ 200 k para el
revisor final y su vuelta 2; 5 bloques ≈ 1,5 M.
Si un paso llega a su tope sin cerrar, **se para y se informa**; no se sigue gastando. Un solo
agente activo cada vez.

## 6. Progreso (objetivo, no estimado)

`% = objetivos D cerrados / objetivos D totales` del dossier. `PROGRESO.txt` muestra la barra,
el bloque en curso y la tabla bloque × D1…D11 con ✔/✘. La barra solo avanza cuando el script o
un revisor cierra un objetivo.

## 7. Cómo dividir en bloques
4–6 bloques por dossier: uno por posición de examen o tema (8–15 páginas cada uno), ordenados
por peso en la nota, y un último bloque de hojas, drills y simulacro. Ejemplo (Máquinas y
Mecanismos): B1 Problema 1 · B2 Problema 2 · B3 Test regulación · B4 Test equilibrado ·
B5 Hojas, drills y simulacro. Los temas aún no dados en clase son bloques «provisionales»:
se cierran igual y se revisan cuando se den.

## 8. Qué se hace con lo ya construido

Si ya hay un dossier a medias, no se tira: cada bloque **parte del texto existente**: se escribe su contrato, se
pasa `qa_bloque.py` para ver qué objetivos D ya cumple, y solo se trabaja lo que falla (los
informes de `qa/` ya dicen qué es bloqueante).
El script `scripts/qa_bloque.py` y las macros `\termino`, `\ejid`, `pasos`/`\paso` y `solucion`
ya están en la skill (2 dic). Uso: `python qa_bloque.py <build_dir> contratos/Bn.json --progreso ../PROGRESO.txt`.
