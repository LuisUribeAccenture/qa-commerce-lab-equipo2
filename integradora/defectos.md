# Reporte de defectos

> El registro aplica Lab 3.2, S04, S06 y S08 al describir cada defecto con requisito, pasos, resultados, evidencia y severidad. Se reservó BUG-06 para el aviso de stock cero y se conservaron los IDs de la rama base.

| ID | Título | Severidad | Requisito | Estado | Prueba que lo detecta |
|---|---|---|---|---|---|
| BUG-01 | La API acepta 11 unidades del mismo producto | Media | RN-05 | Abierto | Caso 11 de `test_cantidad_en_carrito` |
| BUG-02 | El carrito y el checkout difieren en el umbral de envío | Media | RN-08, CA-09.4 | Abierto | `test_carrito_y_checkout_coinciden_en_el_umbral` |
| BUG-03 | El campo de descuento del carrito llega como cadena | Media | OpenAPI `CartOut` | Abierto | `test_carrito_cumple_el_contrato` |
| BUG-04 | El checkout expone datos personales al rechazar un código postal inválido | Alta | RNF-04 | Abierto | `test_error_de_direccion_sin_datos_personales` |
| BUG-06 | Falta el aviso de últimas unidades en el detalle con stock cero | Baja | CA-05.2 | Pendiente de negocio | Caso 0 de `test_detalle_ultimas_unidades` |
| BUG-07 | El botón Agregar de Android sigue habilitado para un agotado | Media | CA-03.3 | Reproducción nativa pendiente | `test_producto_agotado_no_se_puede_agregar` |

---

## BUG-04 · El checkout expone datos personales al rechazar un código postal inválido

- **Requisito** RNF-04 exige que los mensajes de error y los registros omitan datos personales. CA-10.2 exige un código postal de cinco dígitos. [Requisitos](../docs/requisitos.md)
- **Severidad** Alta por la exposición del teléfono de contacto en el mensaje de error.
- **Entorno** Aplicación web local de QA Commerce Lab, con Chromium y Playwright.
- **Datos de prueba** Cuenta de ejemplo del laboratorio, un Teclado Mecánico Kappa y código postal `640`.

**Pasos para reproducir**

1. Iniciar sesión con la cuenta de ejemplo y agregar un Teclado Mecánico Kappa al carrito.
2. Abrir el checkout, cambiar el código postal a `640` y enviar el formulario de dirección.

**Resultado esperado** El checkout rechaza el código postal y muestra un error de validación sin datos personales.

**Resultado obtenido** El checkout rechaza el código postal y muestra el nombre del cliente y su teléfono de contacto en `#checkout-error`.

**Evidencia** En dos ejecuciones aisladas previas a la marca `xfail`, la aserción que verifica la ausencia del nombre falló y el mensaje recibido incluía también el teléfono sintético.

La revisión del código identifica que esa rama también registra el correo y la dirección completa. [Prueba web](../tests/web/test_regresion_nocturna.py) · [Validación de dirección](../app/routes/orders.py#L56-L62)

## BUG-01 · La API acepta 11 unidades por producto

**Severidad** Media. RN-05 limita la cantidad de un producto a diez unidades y al stock disponible.

**Pasos** Con una cuenta de prueba, un carrito vacío y un producto con al menos 11 unidades, ejecutar el caso de frontera de alta con cantidad 11.

**Esperado** HTTP 400 y el carrito sigue vacío. **Observado** La API acepta el alta. Lab 06 registró HTTP 200 y el caso local está marcado como `xfail`. La web rechaza 11 unidades en el detalle. [Prueba local](../tests/data/test_frontera_api.py) · [BUG-05 en Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/defectos.md)

## BUG-02 · El carrito y el checkout discrepan con subtotal de $999.00

**Severidad** Media. RN-08 y CA-09.4 determinan el envío y el total que se muestra al cliente.

**Pasos** Con una cuenta de prueba, agregar dos unidades del producto de $499.50 del seed, confirmar el subtotal de $999.00 y avanzar del carrito al checkout.

**Esperado** En ambos pasos se cobra el envío de $99.00 porque el subtotal es igual al umbral. El total esperado es $1,098.00. **Observado** El carrito y el checkout muestran totales distintos para la misma compra. Se conserva el `xfail` estricto. [Prueba web](../tests/web/test_carrito.py) · [Salida histórica](resultados_pytest.txt)

## BUG-03 · El descuento del carrito incumple su tipo en OpenAPI

**Severidad** Media. Los clientes de la API reciben un tipo incompatible con el contrato de `CartOut`.

**Pasos** Agregar una unidad disponible con una cuenta de prueba y validar el JSON de carrito contra `CartOut`.

**Esperado** El campo `discount` tiene tipo numérico. **Observado** El campo llega como cadena. El validador de esquema registra un fallo esperado. [Prueba API](../tests/api/test_carrito_api.py) · [Salida histórica](resultados_pytest.txt)

## BUG-06 · El detalle omite el aviso de últimas unidades con stock cero

**Severidad** Baja. CA-05.2 pide «¡Últimas unidades!» para cinco unidades o menos. CA-03.3 sigue cubriendo la etiqueta «Agotado» del catálogo.

**Pasos** Crear un producto sintético activo con stock cero, abrir su detalle por ID y comprobar stock, disponibilidad y el indicador del aviso.

**Esperado** HTTP 200, stock cero y `available: false`. Según la lectura literal de CA-05.2, `low_stock` es `true`. **Observado** HTTP 200 y `low_stock: false`. El fallo esperado se limita a la ausencia del aviso con un detalle válido. El comportamiento deseado con stock cero sigue pendiente de negocio. [Prueba de frontera](../tests/data/test_frontera_api.py) · [BUG-01 en Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/defectos.md)

## BUG-07 · Android presenta el control Agregar habilitado en un agotado

**Severidad** Media. CA-03.3 exige impedir el alta de un producto sin existencias.

**Pasos** En Appium, iniciar sesión con una cuenta sintética, buscar «Disco SSD» y revisar la etiqueta y el control «Agregar» del Disco SSD Externo 1 TB.

**Esperado** Etiqueta «Agotado» y botón deshabilitado. **Observado en Lab 07** La prueba documenta un botón habilitado como fallo esperado. La reproducción nativa queda pendiente cuando Appium esté disponible. [Prueba Android](../tests/mobile/test_catalogo_movil.py)

Lab 06 también registró hallazgos históricos de cuentas y órdenes. Su registro conserva los identificadores de esa rama. [Reporte de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/defectos.md)
