# Reporte de rendimiento · Equipo B

> En Lab 9.2 se compararon las corridas archivadas con cada SLO. La búsqueda superó los dos umbrales, y la comparación con curl contrastó el costo del orden implícito con el orden por precio.

## 1. Resumen

- Catálogo mixto. Listado y detalle cumplieron. Búsqueda registró 556,52 ms de p95, 56,52 ms sobre la meta de 500 ms. [Salida de catálogo](resultados/catalogo-resumen.txt)
- Área B aislada. Búsqueda registró 554,48 ms de p95, 254,48 ms sobre la meta de 300 ms. Ambas corridas registraron 0 % de errores HTTP. [Salida de área B](resultados/area_b-300ms.txt)
- Segunda medición. Para `search=a`, la mediana pasó de 553,575 ms sin `sort` a 7,243 ms con `sort=price_asc`. Ambas consultas encontraron 34 productos. [Muestras de curl](resultados/busqueda-segunda-medicion.json)

## 2. Qué se probó

- Carga mixta. `k6 run --summary-export perf/resultados/resumen.json perf/catalogo.js` programó 10 navegaciones/s, con una solicitud de listado y una de detalle por iteración, y 5 búsquedas/s durante 1 minuto. Se usaron los términos `a`, `audio`, `teclado`, `mouse` y `smart`. [Script](catalogo.js)
- Área B. `k6 run perf/area_b.js` programó 5 búsquedas/s durante 1 minuto, con p95 menor a 300 ms y menos de 1 % de errores HTTP. [Script del área](area_b.js) · [SLO del laboratorio](slo.md)
- Entorno. QA Commerce Lab en Windows, con Uvicorn 0.54.0, Python 3.14.4 y SQLite de prueba. La segunda medición usó una instancia local en `127.0.0.1:8000` con 38 productos activos del seed. [Datos de la medición](resultados/busqueda-segunda-medicion.json)
- Fecha y versión. Corridas del 7 de diciembre de 2026. Catálogo mixto en la versión guardada en `a9e5877`. Área B aislada y segunda medición en la versión guardada en `e6ef8b0`. [Nota de ejecución](slo.md#nota-para-el-lab-92)

## 3. Resultados

| Endpoint | Solicitudes | med | p95 | p99 | max | Errores HTTP | SLO | ¿Cumple? |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| Listado | 601 | 6,40 ms | 18,89 ms | 26,46 ms | 29,78 ms | 0 | p95 < 300 ms | Sí |
| Detalle | 601 | 4,39 ms | 7,32 ms | 10,03 ms | 27,57 ms | 0 | p95 < 200 ms | Sí |
| Búsqueda en catálogo mixto | 301 | 38,90 ms | 556,52 ms | 561,12 ms | 566,25 ms | 0 | p95 < 500 ms | No |
| **Global del catálogo** | **1.503** | **5,80 ms** | **57,84 ms** | **556,52 ms** | **566,25 ms** | **0** | Errores < 1 % | Sí |
| **Área B · búsqueda aislada** | 301 | 37,08 ms | 554,48 ms | 562,95 ms | 668,79 ms | 0 | p95 < 300 ms | No |

Los tiempos están transcritos de las salidas de k6. Los conteos por endpoint del catálogo se verificaron con los checks del resumen JSON, uno por solicitud, y la tasa de errores HTTP global fue 0 %. En ambas corridas, k6 devolvió `99` por latencia de búsqueda. [Salida de catálogo](resultados/catalogo-resumen.txt) · [Resumen JSON](resultados/resumen.json) · [Salida de área B](resultados/area_b-300ms.txt)

## 4. Hallazgos

- La media del catálogo fue 32,33 ms y su p95 fue 57,84 ms. La latencia problemática aparece en el p99 global de 556,52 ms y en el p95 de búsqueda de 556,52 ms. Con la media global sola se habría pasado por alto el incumplimiento. [Salida de catálogo](resultados/catalogo-resumen.txt)
- Se completaron 902 iteraciones frente a 900 programadas. El resumen no presenta `dropped_iterations` y los conteos alcanzaron las 600 navegaciones y 300 búsquedas nominales. [Configuración](catalogo.js) · [Resumen JSON](resultados/resumen.json)
- El p95 de búsqueda superó 550 ms tanto en la mezcla de catálogo (556,52 ms) como en la corrida aislada (554,48 ms). [Salida de catálogo](resultados/catalogo-resumen.txt) · [Salida de área B](resultados/area_b-300ms.txt)

## 5. Causa probable

La hipótesis fue que las búsquedas con muchas coincidencias pagan un costo por producto al ordenar por relevancia. Medí `time_total` con curl en una instancia recién levantada, con 5 solicitudes secuenciales por variante, orden alternado entre repeticiones y una solicitud de listado de calentamiento. Las 30 solicitudes medidas devolvieron HTTP `200`. [Muestras de curl](resultados/busqueda-segunda-medicion.json)

| Término | Orden | Total de coincidencias | Productos en la página | Mediana de cinco solicitudes |
|---|---|---:|---:|---:|
| `a` | Relevancia (sin `sort`) | 34 | 20 | 553,575 ms |
| `a` | `price_asc` | 34 | 20 | 7,243 ms |
| `audio` | Relevancia | 0 | 0 | 15,621 ms |
| `teclado` | Relevancia | 1 | 1 | 24,986 ms |
| `mouse` | Relevancia | 2 | 2 | 38,620 ms |
| `smart` | Relevancia | 3 | 3 | 54,972 ms |

En el primer par, `search=a` tardó 575,879 ms y `search=a&sort=price_asc` tardó 7,839 ms. En las cinco repeticiones la diferencia entre medianas fue de 546,332 ms con el mismo total de coincidencias. Entre los términos sin `sort`, el mayor total de coincidencias tuvo la mayor mediana. [Muestras de curl](resultados/busqueda-segunda-medicion.json)

En el código, `relevance()` hace una consulta de ventas y espera 15 ms por coincidencia para simular un servicio de recomendaciones. Cuando hay `search` y falta `sort`, la ruta lo llama para todas las filas antes de paginar. Así, las 34 coincidencias de `a` implican 34 × 15 ms = 510 ms de espera programada aunque solo se devuelvan 20 productos. Con `price_asc`, la ruta ordena por precio en SQL y omite `relevance()`. La comparación respalda que el cálculo de relevancia explica la mayor parte de la latencia de `a`. [Función de relevancia](../app/routes/products.py#L25) · [Orden y paginación](../app/routes/products.py#L57)

## 6. Recomendaciones

1. Medir por término en k6 e instrumentar cuántas veces se llama a `relevance()` y cuánto tarda. La referencia es de 34 llamadas esperadas para `a` en los datos base.
2. Evaluar un cálculo de popularidad en lote o precalculado y conservar el orden por relevancia. Verificar el orden y el total de productos antes y después del cambio.
3. Repetir las dos corridas de un minuto con los mismos términos y datos. Comprobar p95 de búsqueda menor a 500 ms en la mezcla y menor a 300 ms en área B, con menos de 1 % de errores HTTP.

## 7. Limitaciones

- Las dos pruebas de carga duran 1 minuto y usan una sola máquina y datos del laboratorio. El ensayo de curl mide 5 solicitudes por variante sin carga concurrente.
- El orden por precio cambia el orden de los resultados. La comparación mide la diferencia entre dos rutas de procesamiento para el mismo conjunto de coincidencias.
- RNF-01 fija un presupuesto de 2 segundos para la carga de página. Verificarlo requiere medir catálogo y carrito en el navegador. Las metas de API de este reporte siguen pendientes de validación con negocio. [RNF-01](../docs/requisitos.md#L229) · [SLO del laboratorio](slo.md)

## 8. Uso de IA

| Sesión | Herramienta | Qué le pedimos | Qué devolvió | Qué estaba incompleto | Cómo lo comprobamos | Qué corregimos |
|---|---|---|---|---|---|---|
| 9.2 | Codex `read-only` | Interpretar `resumen.json`, `catalogo.js` y `slo.md` sin leer `app/`. | Identificó que búsqueda incumplió y propuso que algunas búsquedas tardaban más en procesarse. Citó p99 global de espera de 556,1 ms y p99 de duración de 556,5 ms. | El resumen mezcla términos y el tiempo de espera global no localiza la causa interna. | Contrastamos los percentiles y umbrales contra k6. Después medimos 5 solicitudes por variante con curl y leímos la ruta de productos. | Precisamos la hipótesis con evidencia. La ruta sin `sort` aplica relevancia a 34 coincidencias de `a` y programa 510 ms de espera, mientras la consulta con `price_asc` conserva las 34 coincidencias y omite ese trabajo. |
