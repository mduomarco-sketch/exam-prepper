# Cómo analizar el material y los exámenes

El dossier gira en torno a los **exámenes reales**. El temario explica; los exámenes deciden
qué se estudia y cómo se responde.

## 1. Inventario
- Lista todos los archivos, extrae el texto (`pdftotext -layout`) y clasifícalos:
  temario/apuntes · diapositivas del profesor · hoja resumen/formulario · ejercicios ·
  exámenes resueltos · tests · material de otras titulaciones/años.
- PDFs escaneados o con fórmulas rotas: rasteriza las páginas y míralas como imagen.
- Señala material que **no entra** (otra titulación, otro parcial) y confírmalo con el usuario.

## 2. Radiografía de los exámenes
Para cada examen: fecha, duración, nº de problemas, puntos por apartado y **enunciado literal**.
Construye:
- **Tabla problema-tipo × año** con puntos (alimenta el gráfico de barras de la portada).
- **Frases que se repiten literalmente** («indica un cambio… justificando todos los pasos»,
  «verifica las hipótesis»): marcan lo que se puntúa → plantillas de respuesta.
- **Patrones de resultado** (p. ej. «en los 3 años el factor integrante fue 1/x»).
- **Apartados teóricos** (demostraciones pedidas) → lista de demostraciones obligatorias.
- **Ranking** de lo que más se pregunta con frecuencia real («3/3 parciales», «solo test»).
- **Preguntas de test**: temas, trampas recurrentes, penalización.

## 3. Erratas
Revisa las soluciones oficiales y apuntes con lápiz: raíces mal factorizadas, multiplicidades,
signos, enunciados copiados de otro año. Verifica con cálculo simbólico (sympy) antes de
afirmar que algo es errata. Recógelas en una tabla «Dónde · Qué pone · Qué es correcto» y
avisa de que el resultado final sí es correcto cuando lo sea.

## 4. Mapa a bloques
Agrupa el temario en bloques de estudio ordenados de lo simple a lo compuesto (cada método
se apoya en el anterior). Cada bloque = una sección del dossier + días del plan.
