# Kit de QA asistido por IA · Equipo B

> El índice vincula cada componente de la rúbrica con los archivos consolidados y su evidencia. Incluye el orden de integración, la ejecución del kit y un guion de 12 minutos para la demo.

**Área B · Catálogo, búsqueda y detalle** (HU-03 a HU-05, RNF-01 y RNF-05). El kit también registra dependencias con carrito, privacidad y rendimiento. El trabajo consolidado está en la rama local `Integradora-equipo-b`. [Requisitos](../docs/requisitos.md)

## Qué aporta cada rama

| Rama | Cambios del curso |
|---|---|
| `main` y `equipo-2` | Comparten commit. Conservan los primeros BDD de catálogo, búsqueda y detalle, el generador inicial y seis entradas de bitácora sobre sus límites y reproducibilidad. [Fuente](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/tree/4b899e39a4aff75cc405f996781f4106b5cc4e78) |
| `lab-05-start-equipo-b` | Registra el fixture web aislado de últimas unidades, la primera variante de Page Objects de compra, la Skill de refactorización y la revisión de contrato del área B. [Fuente](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/tree/a1a877cafde99f28c34c57d1d58b39260a2cba15) |
| `lab-06-equipo-b-nov-25` | Añade las fronteras de paginación, stock y búsqueda, tres clientes inválidos reproducibles, pruebas web con dobles de red y una Skill de auditoría con evidencia. Registra defectos con identificadores propios. [Fuente](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/tree/b3322a344849f046510748a7fd963d530f484ef0) |
| `lab-07-equipo-b-final-30nov` | Añade Screen Objects Android, árboles y capturas, pruebas con doble del driver y un flujo de carrito en mobile web con evidencia. [Fuente](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/tree/e481aa6d212b2eea17f4e67dc07af978fd437210) |
| `lab-08-equipo-b-dec-7` | Reúne la estrategia del área, los prompts de QA, la regresión nocturna, su revisión con Codex, la política en borrador y las corridas de rendimiento de catálogo y búsqueda. Es la base del kit consolidado. [Fuente](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/tree/61f9c1836f6294d2a834e7e3154a5dc033854905) |

## Componentes de la rúbrica

| # | Componente | Archivos y resultado de la integración |
|---|---|---|
| 1 | Estrategia y trazabilidad · S1–S3 | Riesgos, preguntas a negocio, 13 casos trazables y 16 escenarios Gherkin. Incluye stock 0, cantidades de carrito fuera de rango y límites de paginación. [Estrategia](estrategia.md) |
| 2 | Biblioteca de prompts · S2 | Las versiones recuperadas y sus notas indican qué funcionó, qué necesitó revisión y de dónde sale la evidencia. La bitácora aporta el contexto de las primeras sesiones. [Biblioteca](../prompts/qa_equipo_b.md) · [Bitácora](bitacora_ia.md) |
| 3 | Datos sintéticos · S3 | `generador.py` conserva los datasets reproducibles usados por móvil y añade tres clientes con un campo inválido. `frontera.py` incorpora paginación 0/19/20/21/41, stock 0/1/4/5/6 y búsqueda por nombre frente a descripción. Las pruebas API comprueban esos casos sin perder las fronteras de carrito y checkout. [Generador](../data/generador.py) · [Fronteras](../data/frontera.py) · [Pruebas](../tests/data/test_frontera_api.py) |
| 4 | Web E2E · S4–S5 | Nueve casos de catálogo en Chromium, con paginación 20/18, ambos órdenes combinados, agotados y la ficha de un producto propio. Los mocks conservan su validación de contrato. [Catálogo](../tests/web/test_catalogo.py) · [Paginación](../tests/web/test_inicio.py) · [Producto propio](../tests/web/test_fixture_propio.py) · [Dobles](../tests/web/test_mocks_red.py) |
| 5 | API · S5–S6 | Once pruebas del Área B recolectan 16 casos. Validan OpenAPI, campos del detalle, paginación, filtros, orden, consultas sin efectos y negativos 404/422. [Suite](../tests/api/test_area_b.py) · [Validador](../tests/api/contrato.py) · [Revisión](../docs/revision_api_area_b.yml) |
| 6 | Móvil · S6–S7 | El smoke del catálogo en perfil iPhone 13 comprueba búsqueda, coincidencia exacta y agotado. Lo complementan el carrito mobile web y tres pruebas del doble Android. La cobertura de RNF-05 es parcial. [Mobile web](../tests/web/test_mobile_web.py) · [Doble Android](../tests/mobile/test_pantallas_arbol.py) · [Captura archivada](../evidencias/mobile_web_carrito.png) |
| 7 | Flujo con Codex · S7–S8 | Dos Skills recuperadas. La auditoría de Lab 06 detectó el alcance excesivo de marcas `xfail`. La revisión de Lab 08 contrastó el diff de una propuesta con sus aserciones y evidencia. [Skill de auditoría](../.agents/skills/revisar-pruebas/SKILL.md) · [Skill de Page Objects](../.agents/skills/refactor-web-page-objects/SKILL.md) · [Evidencia y comentarios](evidencia_skill.md) |
| 8 | Rendimiento · S9 | SLO HTTP con presupuesto y preguntas de negocio, k6 mixto y opcional del área B, reporte y resultados guardados. Búsqueda incumplió 500 ms en carga mixta y 300 ms aislada. La medición de página de RNF-01 queda pendiente. [SLO](../perf/slo.md) · [Catálogo](../perf/catalogo.js) · [Área B](../perf/area_b.js) · [Reporte](../perf/reporte_rendimiento.md) |
| 9 | Defectos · Todo el curso | El registro consolida pasos, esperado, observado, severidad, fuente y estado. Conserva los identificadores de las pruebas locales y asigna BUG-06 al aviso de stock cero para resolver la colisión con RN-05. [Registro](defectos.md) |
| 10 | Bitácora de IA · Todo el curso | Entradas recuperadas de S3 y S6 más las de S8 y S9. Cada entrada registra el encargo, la respuesta, la limitación, cómo se detectó y qué se hizo. [Bitácora](bitacora_ia.md) |
| 11 | Política de IA · S10 | El borrador enumera las acciones autónomas, las que requieren revisión humana y los datos excluidos. Pendiente de aprobación del equipo. [Política](politica_ia.md) |
| 12 | Demo · S10 | Guion de 12 minutos con datos sintéticos, casos verificables y resultados archivados para rendimiento. Alineado con la sección 5 de la guía. Pendiente de ensayo del equipo. [Agenda](#demo-de-12-minutos) |

## Plan de integración

1. Usar Lab 08 como base y cotejar las ramas anteriores para localizar pruebas, datos y evidencia que faltan.
2. Incorporar las fronteras y mocks de Lab 06, conservar los datasets históricos de mobile y documentar el trabajo de Page Objects de Lab 05.
3. Consolidar los entregables en los archivos de la rúbrica. Mantener los resultados por ejecución, unificar los IDs de defectos y vincular cada afirmación con su evidencia.
4. Ejecutar las pruebas del checkout, comprobar los enlaces y preparar el guion de doce minutos con la evidencia validada.

## Cómo ejecutar el kit

Instala las dependencias y Chromium según el [README del proyecto](../README.md). Ejecuta los comandos desde la raíz del checkout.

```bash
python -m data.generador 42
python -m pytest tests/data tests/api -q
python -m pytest tests/web -q
python -m pytest tests/mobile/test_pantallas_arbol.py -q
```

Para ejecutar los casos nativos, inicia Appium y un emulador, y ejecuta `python -m pytest tests/mobile/test_catalogo_movil.py -q`. La alternativa de la rúbrica usa las pruebas del árbol y `python -m pytest tests/web/test_mobile_web.py -q`. Este comando genera `mobile_web_catalogo.png` y `mobile_web_carrito.png` en `test-results/` o en la carpeta indicada con `--output`.

La entrega incluye ambas capturas de la corrida final. [Captura final del catálogo](../evidencias/integradora-final/mobile_web_catalogo.png) · [Captura final del carrito](../evidencias/integradora-final/mobile_web_carrito.png)

Para repetir rendimiento, levanta `uvicorn app.main:app` en una terminal y, en otra, ejecuta `k6 run perf/catalogo.js` y `k6 run perf/area_b.js`. Los umbrales y resultados históricos se encuentran en el [reporte](../perf/reporte_rendimiento.md).

La [salida guardada de la rama base](resultados_pytest.txt) corresponde a la ejecución del 7 de diciembre. La [verificación de integración](resultados_integracion.txt) reúne la corrida histórica y la validación final de 167 casos del 9 de diciembre.

## Demo de 12 minutos

| Minutos | Qué mostrar | Evidencia de respaldo |
|---|---|---|
| 00–01 | Área B y riesgos principales | Matriz, HU-03 a HU-05 y RNF-05 |
| 01–06 | Ejecución de web, API y móvil. Mostrar el resultado de rendimiento | Catálogo, contrato, smoke móvil y resumen k6 |
| 06–08 | Defecto más relevante del área. Mostrar el esperado, el obtenido y la prueba | BUG-06, CA-05.2 y frontera de stock cero |
| 08–10 | Error de IA detectado y su corrección | Diff y revisión de S8. Corrección acotada del subtotal |
| 10–12 | Preguntas | Estrategia, defectos, bitácora y resultados |

Todos los integrantes presentan una parte. Ante un fallo del entorno se muestra la última corrida guardada de pytest o el reporte k6.
