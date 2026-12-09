# SLO del catálogo · Equipo B

> El trabajo de S09 traduce RNF-01 en presupuestos HTTP por operación, con umbrales y preguntas de negocio. La medición de carga completa de página queda como verificación aparte.

## El requisito

> **RNF-01 · Rendimiento.** El sistema debe responder rápido. Las páginas del catálogo y del carrito deben cargar en menos de 2 segundos.

Para medir RNF-01 hay que fijar la carga y la mezcla de tráfico, el percentil, la ventana de medición, las condiciones de red y dispositivo, y los eventos que inician y terminan el cronómetro de la página.

El Lab 9.1 mide la duración de las solicitudes HTTP (`http_req_duration`) en una ventana de un minuto con datos base. Las metas de la API son propuestas para aportar al presupuesto de carga de página de RNF-01 y requieren validación con negocio.

## SLI y SLO por endpoint

| Endpoint | SLI | SLO propuesto | Carga de referencia | Origen |
|---|---|---|---|---|
| `GET /api/products` (listado) | p95 de duración HTTP de las páginas con productos activos | < 300 ms | 10 solicitudes/s durante 1 min | Presupuesto propuesto para RNF-01 |
| `GET /api/products/{id}` (detalle) | p95 de duración HTTP de consultas a productos activos | < 200 ms | 10 solicitudes/s durante 1 min | Presupuesto propuesto para RNF-01 |
| `GET /api/products?search=<término>` (búsqueda) | p95 de duración HTTP de búsquedas con términos amplios y específicos | < 500 ms | 5 solicitudes/s durante 1 min | Presupuesto propuesto para RNF-01 |
| `GET /api/products?search=<término>` (área B aislada) | p95 de duración HTTP de la búsqueda | < 300 ms | 5 solicitudes/s durante 1 min | Umbral del ejercicio del área |
| Errores (todos) | Proporción de solicitudes HTTP fallidas (`http_req_failed`) | < 1 % | 25 solicitudes/s en catálogo o 5 solicitudes/s en área B, durante 1 min | Propuesta del equipo |

`perf/catalogo.js` ejecuta listado, detalle y búsqueda juntos. `perf/area_b.js` ejecuta la búsqueda aislada a 5 solicitudes/s con el objetivo de p95 menor a 300 ms y el mismo límite de errores. Una búsqueda válida con cero coincidencias puede devolver HTTP 200.

## Preguntas para negocio

1. ¿Qué carga y tamaño de catálogo debemos sostener en una hora pico? ¿Son representativas las 10 navegaciones por segundo del ejercicio, cada una con listado y detalle, junto con 5 búsquedas por segundo?
2. ¿El límite de dos segundos se evalúa con p95, p99 u otra meta? ¿Qué ventana se usará para el SLO operativo y qué dispositivos y redes se incluirán? En el laboratorio usamos una ventana de un minuto.
3. ¿La medición comienza al abrir la página? ¿Termina al mostrar los primeros productos del catálogo o los artículos y el total del carrito, o cuando la página permite interactuar?
4. ¿Son adecuados los presupuestos propuestos de 300 ms para listado, 200 ms para detalle y 500 ms para búsqueda bajo carga mixta? ¿Corresponde usar 300 ms para la búsqueda aislada? ¿Qué latencia debemos reservar para la red y el navegador?
5. ¿Qué tasa de errores es aceptable y qué resultados previstos, como la falta de coincidencias o un producto retirado, quedan fuera de ese cálculo?

## Nota para el Lab 9.2

La corrida de un minuto del catálogo registró 1.503 solicitudes y 0 % de errores HTTP. Búsqueda fue el único endpoint que incumplió su SLO. Su p95 fue de 556,52 ms frente al límite de 500 ms y al p95 global de 57,84 ms. Listado y detalle cumplieron con 18,89 ms y 7,32 ms, respectivamente. k6 terminó con código `99` por el umbral de búsqueda. La salida y el resumen exportado están en `perf/resultados/catalogo-resumen.txt` y `perf/resultados/resumen.json`.

La corrida aislada del área B completó 300 búsquedas con 0 % de errores HTTP y un p95 de 558,69 ms. La salida está en `perf/resultados/area_b-verificacion.txt`.

En el ejercicio aislado con umbral de 300 ms, el área B registró un p95 de 554,48 ms y completó 301 búsquedas con 0 % de errores HTTP. k6 devolvió código `99` por el umbral de latencia. La salida está en `perf/resultados/area_b-300ms.txt`.
