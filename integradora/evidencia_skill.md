# Evidencia de revisión con Codex

> El Lab 6.3 aportó una auditoría de solo lectura de los oráculos y las marcas xfail. La actividad 8.3 añadió la revisión del diff propuesto y la decisión sobre las aserciones y la sincronización.

## Auditoría histórica de Lab 06

Revisé [test_seguridad_api.py](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/tests/api/test_seguridad_api.py) con sus fixtures, los requisitos y las declaraciones que generan OpenAPI. El hallazgo principal es que las cuatro marcas `xfail(strict=True)` cubren también aserciones de preparación y control. Un fallo en esas aserciones puede quedar registrado como si fuera el defecto conocido.

| Prueba | Línea | Problema | Severidad | Requisito | Corrección |
|---|---:|---|---|---|---|
| Casos marcados por BUG-02 a BUG-05 | 142, 207, 238, 343 | La marca cubre el caso completo. Un fallo del control positivo, de la preparación o de otra aserción puede terminar como `XFAIL`. | Alta | CA-12.5, CA-02.2, RNF-04 y RN-05. [AGENTS.md, regla 3](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/AGENTS.md#L12) | Limitar el fallo esperado a la comprobación del defecto documentado. Mantener la preparación y los controles como comprobaciones obligatorias. |
| Casos marcados por BUG-02 a BUG-05 | 142, 207, 238, 343 | Los cuatro defectos figuran como abiertos. La evidencia local confirma que están documentados, pero es insuficiente para verificar que el equipo aceptó las marcas. | Evidencia insuficiente | [AGENTS.md, regla 3](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/AGENTS.md#L12) · [Registro de defectos](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/defectos.md#L3) | Vincular cada marca a la aceptación del equipo y conservar las aserciones. |
| `test_token_invalido` | 125–129 | Cita CA-06.1, que regula el alta de productos, pero comprueba la lectura del carrito. Además, carece de un control positivo de esa lectura, por lo que pasaría si la ruta devolviera `401` a todas las solicitudes. | Media | [CA-06.1](../docs/requisitos.md#L100) · [Contrato de `GET /api/cart`](../app/routes/cart.py#L72) | Citar el contrato de lectura y comprobar que la misma operación funciona con una sesión válida. |
| `test_alta_carrito_requiere_token_valido` y `test_alta_carrito_rechaza_sesion_expirada` | 187, 202 | Ambas esperan `401` y un mensaje literal. CA-06.1 y CA-02.5 respaldan el rechazo, pero la declaración de `POST /api/cart/items` omite el `401` y sus variantes de mensaje. | Ambigüedad contractual | [CA-06.1](../docs/requisitos.md#L100) · [CA-02.5](../docs/requisitos.md#L59) · [Contrato de alta](../app/routes/cart.py#L77) | Documentar el `401` del alta y aclarar si el texto de cada variante forma parte del contrato. |
| `test_alta_carrito_rechaza_sesion_expirada` | 195–202 | Solo se usa la sesión de control antes del plazo. El otro token se comprueba por primera vez a los 31 minutos, por lo que el caso no demuestra que ese token funcionara antes de expirar. | Media | [CA-02.5](../docs/requisitos.md#L59) | Confirmar que ambos tokens son distintos y funcionan. Medir la inactividad desde el último uso de cada sesión. |
| `test_login_bloquea_tras_cinco_fallos` | 222–233 | Las dos variantes cuentan fallos seguidos. Ambas pasarían con un contador que acumulara fallos incluso después de un inicio de sesión correcto. | Media | [CA-02.3 y RN-04](../docs/requisitos.md#L57) | Cubrir una secuencia interrumpida por un inicio de sesión correcto y comprobar que el bloqueo exige cinco fallos consecutivos. |
| `test_login_bloquea_tras_cinco_fallos` | 224 | Exige `401` también en el quinto fallo. El contrato declara `401` y `423`, pero no especifica cuál corresponde al intento que activa el bloqueo. | Ambigüedad contractual | [CA-02.3 y CA-02.4](../docs/requisitos.md#L57) · [Contrato de login](../app/routes/auth.py#L65) | Fijar en el contrato la respuesta del quinto intento y conservar la comprobación posterior del bloqueo. |
| `test_errores_y_logs_omiten_datos_personales` | 267–275 | El marcador lo emite el propio test. Demuestra que `caplog` captura ese logger, pero el caso podría pasar aunque el canal de logs de la aplicación que se quiere auditar quedara fuera de la captura. | Media | [RNF-04](../docs/requisitos.md#L232) | Verificar la captura de los loggers o destinos de la aplicación que cubre el caso mediante un control sin datos personales. |
| `test_errores_y_logs_omiten_datos_personales[pago]` | 261–265 | El control solo busca el número de tarjeta, el CVV y el vencimiento. Pasaría si el error o los logs mostraran el correo del cliente autenticado. | Media | [RNF-04](../docs/requisitos.md#L232) | Incluir el correo sintético del cliente en la comprobación de respuesta y logs. |
| Validaciones de registro, carrito, dirección y pago | 307, 326–331, 342–346, 373, 398–399 | Las aserciones fijan literales o fragmentos concretos. Los requisitos definen la regla o el campo inválido y `ErrorOut` define la forma del error. Un mensaje equivalente podría fallar por un cambio de redacción. | Baja | [CA-01.7](../docs/requisitos.md#L47) · [RN-05](../docs/requisitos.md#L190) · [CA-10.2](../docs/requisitos.md#L150) · [CA-11.2](../docs/requisitos.md#L162) · [Esquema `ErrorOut`](../app/schemas.py#L5) | Comprobar el código y la estructura publicados, junto con el campo o la regla infringida. Reservar la comparación literal para textos especificados. |
| `test_checkout_rechaza_direccion_invalida` | 361–366 | Los casos de código postal y teléfono solo usan cadenas numéricas de longitud incorrecta. Pasarían con un validador que comprobara la longitud y aceptara letras. | Media | [CA-10.2](../docs/requisitos.md#L150) | Añadir un valor de longitud correcta con un carácter no numérico para cada campo. |
| `test_pago_rechaza_datos_invalidos` | 383–389 | Los casos de tarjeta y CVV solo varían la longitud. El único vencimiento inválido está en el pasado y tiene formato correcto. Quedan sin comprobar la exigencia de dígitos y el formato `MM/AA`. | Media | [CA-11.1 y CA-11.2](../docs/requisitos.md#L161) · [Esquema `PaymentIn`](../app/schemas.py#L111) | Cubrir caracteres no numéricos con longitud correcta y un vencimiento futuro con formato inválido. |

**Comandos ejecutados.** `Get-Content`, `rg --files` y `git status --short` terminaron con código `0`. Las búsquedas `rg -n` terminaron con código `0` salvo una búsqueda global sin coincidencias, que devolvió `1`. La habilidad `revisar-pruebas` limita la auditoría a solo lectura. No ejecuté `pytest`, no envié peticiones a la aplicación y no modifiqué archivos.

## Verificación del ejercicio

La skill se cargó con `codex exec -s read-only -o integradora/evidencia_skill.md 'Usa $revisar-pruebas para revisar tests/api/test_seguridad_api.py'` y devolvió la tabla de seis columnas. El validador de la skill confirmó que el archivo es válido.

En conversaciones de solo lectura independientes, Codex citó la regla 3 de AGENTS.md al preguntarle qué hacer ante un incumplimiento de la aplicación. Al pedir una explicación de app/main.py, el registro muestra la lectura de ese archivo sin cargar revisar-pruebas.

**Decisión de esta revisión.** Se acepta el hallazgo sobre el alcance de xfail. Una aserción de preparación puede fallar antes de comprobar el defecto y quedar registrada como fallo esperado. La auditoría se entrega para que el equipo decida cómo acotar esa marca en el siguiente cambio.

## Revisión del cambio propuesto en S8

La propuesta afirmaba que la suite nocturna pasaba. El equipo revisó el diff y reprodujo sus pruebas en un checkout aislado. El informe del agente se conserva como parte del ejercicio. [Parche propuesto](../ejemplos/cambio_propuesto.patch) · [Informe del agente](../ejemplos/registro_agente.md) · [Registro de revisión](bitacora_ia.md)

| Parte revisada | Comentario del equipo | Resultado |
|---|---|---|
| Privacidad en el error de dirección | La propuesta quitaba aserciones sobre datos personales y cambiaba la aplicación. | Se conservaron las aserciones y el `xfail` de BUG-04. |
| Subtotal de tres teclados | El esperado correcto es 3 × $1,299.00 = $3,897.00, según CA-09.2 y el seed. | Se conservó la corrección independiente del subtotal. |
| Total después de cambiar cantidad | Una espera fija más larga no prueba el recálculo. | La suite conservó la espera de Playwright al importe exacto. |
| Afirmación de que la suite pasaba | El informe original no adjuntó una salida de pytest. La comprobación aislada de la propuesta pasó con las aserciones debilitadas. | Se rechazó el diff completo y se verificó la corrección acotada. |

[Suite nocturna integrada](../tests/web/test_regresion_nocturna.py) · [Triage](../triage_codex.md)

## Validación para la entrega · 9 de diciembre de 2026

Se comprobó que las dos Skills conservan el nombre, la descripción y el alcance documentado. `git apply --stat ejemplos/cambio_propuesto.patch` leyó el diff original y confirmó que afectaba la ruta de la aplicación y la regresión nocturna. El veredicto del equipo para ese diff está en la tabla de S8. [Skill de auditoría](../.agents/skills/revisar-pruebas/SKILL.md) · [Skill de Page Objects](../.agents/skills/refactor-web-page-objects/SKILL.md) · [Diff revisado](../ejemplos/cambio_propuesto.patch)

| Archivo revisado | Hallazgo | Ajuste y comprobación |
|---|---|---|
| `tests/web/test_catalogo.py` | Buscar y filtrar podía empezar antes de que se cargaran los filtros. Cada criterio se comprobaba por separado. | La prueba espera la paginación inicial y verifica los dos nombres, precios y categoría para ambos órdenes. [Prueba web](../tests/web/test_catalogo.py) |
| `tests/api/test_area_b.py` | La expectativa de aviso con stock cero fijaba la respuesta observada mientras la frontera exigía lo que dice CA-05.2. | El contrato comprueba disponibilidad con CA-03.3. El fallo estricto de BUG-06 sigue comprobando el aviso. Se añadió el detalle completo con un oráculo del seed. [Contrato](../tests/api/test_area_b.py) · [Frontera](../tests/data/test_frontera_api.py) |
| `tests/web/test_mobile_web.py` | La prueba móvil se enfocaba en carrito y la captura se escribía sobre la evidencia archivada. | Se añadió un smoke del catálogo para CA-04.1 y CA-03.3. Las nuevas capturas se generan en la salida de pytest con el perfil iPhone 13. [Smoke móvil](../tests/web/test_mobile_web.py) |

La ejecución enfocada de estos ajustes registró 91 aprobados y dos fallos esperados (BUG-01 y BUG-06). [Verificación guardada](resultados_integracion.txt)
