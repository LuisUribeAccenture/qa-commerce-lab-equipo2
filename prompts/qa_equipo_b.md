# Prompts de QA · Equipo B

> La biblioteca guarda encargos y resultados de revisión, desde comprobar datos y oráculos hasta separar roles en S08. Las solicitudes originales de la integración se conservan al final.

Versiones reutilizables de los encargos aplicados al catálogo, las pruebas y sus evidencias.

## Revisión de contrato de catálogo · versión de Lab 05

```text
Revisa tests/api/test_area_b.py contra HU-03, HU-04, HU-05 y el contrato local
OpenAPI. Para cada caso explica el oráculo, verifica el esquema y marca si
faltan casos negativos, de frontera o de efectos secundarios. Usa el seed
como fuente independiente cuando el requisito no fije un valor concreto.
No edites la aplicación.
```

**Verificación.** Usar el seed como oráculo corrigió los esperados derivados de la respuesta. Se revisaron esquemas y estados negativos. [Evidencia de revisión](../docs/revision_api_area_b.yml)

## Triage de regresión · versión de S8.1

```text
Pide a analista que clasifique cada falla de la regresión nocturna con su
requisito y evidencia. Automation corrige solo las pruebas o documenta el
defecto de producto con xfail estricto y referencia. Pide a revisor que
verifique el diff y muestra la salida real de pytest.
```

**Verificación.** La clasificación distinguió producto, prueba e inestabilidad. Se corrigió la colisión inicial del ID de privacidad y se conservaron las aserciones. [Resultado del triage](../triage_codex.md)

## Revisión en paralelo · versión de S8.2

```text
Revisa ejemplos/conftest.py con rev_oraculos, rev_esperas y rev_datos.
Espera a los tres. Consolida por prueba, línea, problema, revisor y severidad,
y distingue coincidencias de observaciones complementarias. Solo lectura.
```

**Verificación.** La división permitió comparar perspectivas. Hubo un hallazgo duplicado de reinicio de fixtures y fue necesario precisar el alcance de los revisores. [Resultado de la revisión](../revision_paralela.md)

## Rendimiento de búsqueda · versión de S9.1

```text
En perf/catalogo.js agrega búsqueda con constant-arrival-rate a 5 llegadas
por segundo durante 1 minuto. Etiqueta las solicitudes por endpoint, aplica
los SLO en perf/slo.md y conserva el escenario navegar. Para el análisis
lee el resumen JSON, contrasta los percentiles y separa causas comprobadas
de hipótesis. No cambies los límites para obtener un pase.
```

**Verificación.** Se preservaron los objetivos del escenario de búsqueda. La primera versión alteró la navegación y se restauró antes de medir. [Reporte y mediciones](../perf/reporte_rendimiento.md)

## Auditoría de oráculos · versión de Lab 06

```text
Usa $revisar-pruebas para revisar tests/api/test_seguridad_api.py
```

**Verificación.** La revisión encontró que un `xfail` de caso completo podía ocultar un fallo de preparación. La evidencia de esa sesión tampoco confirmaba la aceptación de las marcas por el equipo. La corrección de la integración limita el nuevo fallo esperado de stock cero a la discrepancia conocida. [Evidencia de la Skill](../integradora/evidencia_skill.md) · [Prueba de frontera](../tests/data/test_frontera_api.py)

La bitácora de S3 conserva los encargos sobre semilla, fechas, correos y pruebas pendientes. [Bitácora de IA](../integradora/bitacora_ia.md)

## Prompts de la sesión de integración · 8 de diciembre de 2026

Texto original de los encargos de esta conversación, en el orden en que se realizaron.

### 1. Consolidar la estrategia del área B

```text
Do a merge between the file integradora/estrategia.md content and the content of the following file -  https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/lab-06-equipo-b-nov-25/integradora/estrategia.md?plain=1

Take all the different information and auto complete the rest of the information, if possible also check all the other branches inside the provided git project and pull the different content to create an absolute file.
```

**Resultado y revisión.** La comparación añadió los BDD y las fronteras ausentes. La revisión detectó dos usos distintos de BUG-01 y una diferencia de interpretación con stock cero. [Estrategia](../integradora/estrategia.md)

### 2. Publicar el trabajo de las últimas 24 horas

```text
Take all the changes done in the last 24 hours in my project, create a new branch inside the following git project - https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2 and push the changes, we can label the branch as "lab-08-equipo-b-dec-7"
```

**Resultado y revisión.** Se publicaron cuatro commits recientes, los archivos de trabajo y la evidencia guardada. La publicación inicial necesitó el gestor de credenciales de Git y el commit remoto se verificó después. [Rama publicada](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/tree/lab-08-equipo-b-dec-7)

### 3. Auditar la rúbrica e integrar el curso en una rama local

```text
Using the provided table, look through all the branches inside the following git project - https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2
Create a plan to compile all the information and changes through-out the sessions we had for the course and give me a summary of all the changes that were made, try to analyze the provided table and information requested by the exercise broken by each one of the files. After the summary is provided, please proceed to create a new branch on my local called "Integradora-equipo-b" and then to perform the merge of those files in my local project so we can analyze the result.
```

Adjunto del encargo: captura de la rúbrica de 12 componentes de la actividad integradora.

**Resultado y revisión.** Se cotejaron seis ramas y se integraron los aportes que faltaban en Lab 08. La suite dio 147 aprobados, 6 omitidos por falta de Appium y 9 fallos esperados. [Índice de la integración](../integradora/README.md) · [Resultados](../integradora/resultados_integracion.txt)

### 4. Registrar el análisis y los prompts

```text
Perform the following changes:
- Create a new md file inside docs folder containing the summary of all the analysis done in the last instruction
- Please include the prompts from this session on the prompts/qa_equipo_b.md
```

**Resultado y revisión.** El análisis quedó reunido por rama, archivo y componente de la rúbrica. Esta sección registra los cuatro encargos con su texto original. [Resumen del análisis](../docs/resumen_integracion_equipo_b.md)

## Validación de la entrega · 9 de diciembre de 2026

```text
Now take bullets 4 through 7 and perform all the necessary updates to deliver a top-notch quality work for my project, validate all the information and ensure everything is aligned, double check the entire project to make sure points 1 to 3 are also covered.
```

El encargo adjuntó `Actividad_integradora.pdf`. La comprobación contra la rúbrica encontró tres huecos: un caso web combinado, un smoke móvil del catálogo y una expectativa de stock cero en API que contradecía la frontera literal. Tras los ajustes se verificaron 16 escenarios con el parser de Gherkin, la repetición de la semilla 42 y la ejecución de los casos del área. [Estrategia](../integradora/estrategia.md) · [Revisión](../integradora/evidencia_skill.md) · [Resultados](../integradora/resultados_integracion.txt)
