# Prompts de QA · Equipo B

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
