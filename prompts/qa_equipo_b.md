# Prompts de QA · Equipo B

Versiones reutilizables de los encargos aplicados al catálogo, las pruebas y sus evidencias.

## Revisión de contrato de catálogo

```text
Revisa tests/api/test_area_b.py contra HU-03, HU-04, HU-05 y el contrato local
OpenAPI. Para cada caso explica el oráculo, verifica el esquema y marca si
faltan casos negativos, de frontera o de efectos secundarios. Usa el seed
como fuente independiente cuando el requisito no fije un valor concreto.
No edites la aplicación.
```

[Evidencia de revisión](../docs/revision_api_area_b.yml)

## Triage de regresión

```text
Pide a analista que clasifique cada falla de la regresión nocturna con su
requisito y evidencia. Automation corrige solo las pruebas o documenta el
defecto de producto con xfail estricto y referencia. Pide a revisor que
verifique el diff y muestra la salida real de pytest.
```

[Resultado del triage](../triage_codex.md)

## Revisión en paralelo

```text
Revisa ejemplos/conftest.py con rev_oraculos, rev_esperas y rev_datos.
Espera a los tres. Consolida por prueba, línea, problema, revisor y severidad,
y distingue coincidencias de observaciones complementarias. Solo lectura.
```

[Resultado de la revisión](../revision_paralela.md)

## Rendimiento de búsqueda

```text
En perf/catalogo.js agrega búsqueda con constant-arrival-rate a 5 llegadas
por segundo durante 1 minuto. Etiqueta las solicitudes por endpoint, aplica
los SLO en perf/slo.md y conserva el escenario navegar. Para el análisis
lee el resumen JSON, contrasta los percentiles y separa causas comprobadas
de hipótesis. No cambies los límites para obtener un pase.
```

[Reporte y mediciones](../perf/reporte_rendimiento.md)
