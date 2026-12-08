# Reporte de defectos

| ID | Título | Severidad | Requisito | Estado | Prueba que lo detecta |
|---|---|---|---|---|---|
| BUG-04 | El checkout expone datos personales al rechazar un código postal inválido | Alta | RNF-04 | Abierto | `test_error_de_direccion_sin_datos_personales` |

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
