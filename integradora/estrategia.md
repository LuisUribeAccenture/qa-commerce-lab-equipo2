# Estrategia y matriz de pruebas · Equipo B

> La matriz parte de los oráculos del Área B y de las fronteras solicitadas en Lab 3.2. Relaciona riesgos y 16 escenarios con cobertura web, de API y móvil, además de las preguntas abiertas a negocio.

## 1. Alcance del área

El área B cubre catálogo, búsqueda y detalle (HU-03 a HU-05), rendimiento (RNF-01) y compatibilidad (RNF-05). El catálogo público muestra productos activos y su disponibilidad. La búsqueda por nombre, el filtro por categoría y el orden por precio se pueden combinar. Desde el detalle, un cliente autenticado puede agregar de 1 a 10 unidades por producto, hasta las existencias disponibles (CA-06.1, CA-06.2 y RN-05). [Requisitos del producto](../docs/requisitos.md)

La API verifica reglas de negocio y el contrato OpenAPI. Playwright comprueba el catálogo y el flujo hacia el carrito en Chromium de escritorio y con perfil móvil. Appium cubre la búsqueda y el estado de agotado en Android. Los ensayos k6 cubren el presupuesto HTTP de RNF-01 y la regresión nocturna web verifica la privacidad de los errores de dirección (RNF-04 y CA-10.2). El desafío de datos de registro aporta evidencia transversal para CA-01.3, RN-02 y RN-03.

## 2. Riesgos

| ID | Riesgo | Impacto | Probabilidad | Cómo lo cubrimos |
|---|---|---|---|---|
| R1 | Mostrar productos inactivos o permitir agregar productos agotados | Alto | Media | Listado, búsqueda y detalle por ID en API. Etiqueta y control de carrito en web y Android. |
| R2 | Perder o repetir productos al paginar | Medio | Media | Dos páginas de 20 y 18 con los 38 activos del seed local. El set remoto cubre 0, 19, 20, 21 y 41 activos y compara los IDs con los creados. |
| R3 | Ignorar el filtro, invertir el orden o informar mal una búsqueda vacía | Medio | Media | Nombre, categoría y precio combinados, ambos sentidos de orden, búsquedas sin coincidencias y entradas inválidas. |
| R4 | Incumplir la meta de latencia para términos amplios | Alto | Alta | Umbrales k6 por operación y comparación con curl con y sin orden explícito. |
| R5 | Mostrar mal la disponibilidad o el aviso de últimas unidades | Medio | Media | Fronteras de stock 0, 1, 4, 5 y 6. El caso de 0 conserva la diferencia entre CA-05.2 y el comportamiento observado. |
| R6 | Aceptar una cantidad fuera del rango permitido o mayor que el stock | Alto | Media | Altas con 0, 1, 10 y 11 unidades, y un caso de exceso de stock. Se revisa el mensaje web y la respuesta de la API. |
| R7 | Exponer datos personales en errores de dirección o en logs | Alto | Media | Regresión web con dirección sintética y revisión del hallazgo registrado en API. |
| R8 | Impedir buscar o comprar en una pantalla pequeña o en un navegador admitido | Alto | Media | Catálogo y carrito en Chromium con perfil iPhone 13. Pendiente la matriz completa de RNF-05. |

## 3. Preguntas para negocio

| Requisito | Qué debe definirse | Pregunta | Supuesto de laboratorio |
|---|---|---|---|
| CA-04.1 | Normalización de la búsqueda por nombre | ¿Deben coincidir términos con diferencias de mayúsculas, acentos o espacios? | Las pruebas usan el formato visible del nombre. La frontera remota incluye un término que solo figura en la descripción y espera cero coincidencias. |
| CA-04.3 | Orden entre productos de igual precio | ¿Qué criterio desempata los productos de igual precio, incluso entre páginas? | Los ejemplos de orden usan precios distintos y los de paginación verifican el conjunto de IDs. |
| CA-05.2 y CA-03.3 | Aviso en el detalle al llegar a cero | ¿Debe mostrarse «¡Últimas unidades!» junto a «Agotado» cuando hay 0 unidades? | El contrato comprueba stock cero y `available: false` con CA-03.3. La frontera literal de CA-05.2 espera el aviso y se registra como BUG-06. |
| RNF-01 | Carga, ventana y punto de medición de la página | ¿Qué percentil, mezcla, dispositivo y red se usarán? ¿Cuándo se considera lista la página? | Se usa una prueba HTTP local de un minuto con metas propuestas por operación. La medición de carga de página queda pendiente. [SLO y preguntas](../perf/slo.md) |

## 4. Matriz de trazabilidad

La columna de resultados recoge las ejecuciones guardadas y su alcance. Las pruebas de contrato validan tanto la estructura como los datos de negocio. Los criterios de aceptación, el seed y los IDs devueltos al crear los fixtures fijan los resultados esperados. [Revisión de API](../docs/revision_api_area_b.yml) · [Seed local](../app/seed.py) · [Salida local de pytest](resultados_pytest.txt)

La revisión de API de Lab 05 registra 16 pruebas aprobadas con `pytest tests/api -v`. Validó los esquemas de categoría, listado, detalle y errores HTTP 404 y 422, además de los valores esperados del seed. [Revisión de API de Lab 05](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/a1a877cafde99f28c34c57d1d58b39260a2cba15/docs/revision_api_area_b.yml)

| Caso | Requisito | Técnica | Nivel | Evidencia automatizada | Resultado documentado |
|---|---|---|---|---|---|
| TC-B01 | CA-03.2, CA-03.4 | Paginación, unicidad y exclusión | API, web | `test_paginas_del_catalogo_no_repiten_productos`, `test_el_catalogo_muestra_las_dos_paginas`, `test_detalle_de_producto_no_publicado_devuelve_404` y `test_paginacion_catalogo` | 20 + 18 sin duplicados ni inactivos. La API también verifica 0, 19, 20, 21 y 41 activos. |
| TC-B02 | CA-04.1 a CA-04.4 | Búsqueda, filtro y orden combinados | API, web | `test_busqueda_combina_nombre_categoria_y_orden`, `test_busqueda_filtra_y_ordena_en_la_misma_consulta` y casos individuales de nombre, categoría y precio | Se comparan los dos nombres, sus precios, la categoría y el orden exacto en ambos sentidos. |
| TC-B03 | CA-04.5 | Particiones sin coincidencias, coincidencia inactiva o término en descripción | API, web | `test_busqueda_sin_productos_visibles`, `test_busqueda_sin_resultados` y `test_busqueda_por_nombre` en Lab 06 | Local aprobado. API HTTP 200 con lista vacía y web con texto exacto y cero tarjetas. El caso remoto de término solo en descripción también pasó. |
| TC-B04 | CA-03.3, CA-05.1, CA-05.2 | Frontera de stock y control de compra | API, web | `test_detalle_agotado_informa_stock_cero`, `test_detalle_informa_disponibilidad_y_stock_bajo`, `test_detalle_ultimas_unidades`, `test_producto_agotado_no_se_puede_agregar` y `test_tarjeta_y_detalle_muestran_los_datos_del_producto` | Disponibilidad falsa con 0, aviso con 3 y 5 y ausencia del aviso con 6. BUG-06 conserva la frontera de CA-05.2 con cero. |
| TC-B05 | CA-04.1, CA-03.3 | Smoke móvil de búsqueda y agotado | Web móvil, Android | `test_smoke_catalogo_en_mobile_web`, `test_buscar_teclado` y `test_producto_agotado_no_se_puede_agregar` | El smoke comprueba una coincidencia, la etiqueta y el botón deshabilitado. Los casos nativos requieren Appium. |
| TC-B06 | CA-03.2, CA-04.3 y OpenAPI | Entradas inválidas y detalle inexistente | API | `test_catalogo_rechaza_parametros_fuera_del_contrato`, `test_detalle_rechaza_identificador_no_entero`, `test_detalle_de_producto_no_publicado_devuelve_404` | Local aprobado. Página 0, orden inválido e ID no entero devuelven HTTP 422. Producto inactivo o inexistente devuelve HTTP 404. |
| TC-B07 | RNF-01 | Carga a tasa constante | API | [Carga mixta](../perf/catalogo.js) y [búsqueda aislada](../perf/area_b.js) | Listado y detalle cumplieron el SLO HTTP propuesto. Búsqueda incumplió en ambas corridas. La carga de página sigue pendiente. |
| TC-B08 | RNF-04, CA-10.2 | Error de dirección y privacidad | Web, API | `test_error_de_direccion_sin_datos_personales` y prueba de respuesta y logs de Lab 06 | `xfail` local por BUG-04 en web. Lab 06 también reportó exposición en la respuesta de API y en logs. |
| TC-B09 | CA-03.1, CA-05.1 | Campos de catálogo y detalle | API, web | `test_detalle_expone_los_datos_del_producto_activo` y `test_tarjeta_y_detalle_muestran_los_datos_del_producto` | El fixture comprueba la tarjeta y los seis campos del detalle. La API coteja los datos del teclado con el seed y valida ProductOut. |
| TC-B10 | CA-05.3, CA-06.1, CA-06.2, RN-05 | Cantidad válida, fuera de rango y superior al stock | API, web | `test_agregar_actualiza_el_contador`, `test_cantidad_mayor_a_10_se_rechaza_en_la_web`, `test_agregar_requiere_sesion`, `test_cantidad_en_carrito` y `test_mas_unidades_que_el_stock` | La web acepta 2 desde el detalle y rechaza 11. La API rechaza altas sin sesión, 0 y exceso de stock, acepta 1 y 10, y registra `xfail` para 11. |
| TC-B11 | CA-05.1, CA-11.4 | Efectos secundarios al consultar el catálogo | API | `test_consultar_catalogo_no_descuenta_existencias` | Local aprobado. El Teclado Mecánico Kappa conserva las 35 unidades del seed antes y después de la consulta. |
| TC-B12 | CA-01.3, CA-01.4, CA-01.5, RN-02, RN-03 | Una mutación por cliente sintético | API | `test_registro_rechaza_clientes_invalidos` en Lab 06 | Los tres inválidos devolvieron HTTP 400 y cada respuesta señaló solo el campo mutado. Los tres clientes base obtuvieron HTTP 201. |
| TC-B13 | RNF-05 | Compatibilidad en pantalla pequeña | Web móvil, doble Android | `test_smoke_catalogo_en_mobile_web`, `test_flujo_de_compra_en_mobile_web` y `test_pantallas_arbol.py` | Cobertura parcial con Chromium en perfil iPhone 13 y lecturas del árbol Android. Pendiente la matriz completa de navegadores y dispositivos. |

[Pruebas de API del área](../tests/api/test_area_b.py) · [Contrato de catálogo](../tests/api/test_productos_api.py) · [Pruebas web](../tests/web/test_catalogo.py) · [Pruebas Android](../tests/mobile/test_catalogo_movil.py) · [Fronteras locales](../tests/data/test_frontera_api.py) · [Fronteras de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/tests/data/test_frontera_api.py)

[Carrito en API](../tests/api/test_carrito_api.py) · [Carrito en web](../tests/web/test_carrito.py) · [Regresión nocturna](../tests/web/test_regresion_nocturna.py)

## 5. Escenarios BDD

Taza, Jarra, Balón, Tenis y Gorra son ejemplos de los escenarios remotos. Para ejecutarlos se preparan sus propios datos de prueba. Los ejemplos con Laptop y Disco SSD usan el seed local. Las pruebas que intentan modificar el carrito parten de una sesión autenticada para comprobar la regla de stock o de cantidad.

### 5.1 HU-03 · Consulta del catálogo

```gherkin
# language: es
Característica: Consulta del catálogo

  @HU-03 @CA-03.1
  Escenario: Mostrar los datos de un producto activo
    Dado que "Taza" está activa, tiene una imagen, cuesta 120 MXN y tiene 8 unidades
    Cuando un visitante consulta el catálogo
    Entonces la tarjeta muestra la imagen, el nombre "Taza" y el precio de 120 MXN
    Y la disponibilidad es visible

  @HU-03 @CA-03.2
  Esquema del escenario: Paginar los productos activos de 20 en 20
    Dado que hay <total> productos activos
    Cuando el visitante recorre las páginas del catálogo
    Entonces la primera página contiene <primera> productos
    Y la página <ultima_pagina> contiene <ultima_cantidad> productos
    Y cada producto activo aparece una sola vez

    Ejemplos:
      | total | primera | ultima_pagina | ultima_cantidad |
      | 20    | 20      | 1             | 20              |
      | 21    | 20      | 2             | 1               |
      | 41    | 20      | 3             | 1               |

  @HU-03 @CA-03.3
  Esquema del escenario: Mostrar como agotado un producto sin existencias
    Dado que "<producto>" está activo y tiene 0 unidades
    Cuando un visitante consulta su tarjeta en el catálogo
    Entonces la tarjeta muestra "Agotado"
    Y el control para agregarlo al carrito está deshabilitado

    Ejemplos:
      | producto              |
      | Taza                  |
      | Disco SSD Externo 1 TB |

  @HU-03 @CA-03.3
  Escenario: Impedir que se agregue un producto agotado
    Dado un cliente autenticado con el carrito vacío
    Y que "Taza" tiene 0 unidades disponibles
    Cuando el cliente intenta agregar una "Taza"
    Entonces el carrito sigue vacío

  @HU-03 @CA-03.4
  Escenario: Excluir los productos inactivos
    Dado que "Taza" está activa y "Jarra" está inactiva
    Cuando el visitante consulta el catálogo
    Entonces "Taza" aparece una vez
    Y "Jarra" no aparece
```

### 5.2 HU-04 · Búsqueda y filtrado

```gherkin
# language: es
Característica: Búsqueda y filtrado de productos

  @HU-04 @CA-04.1
  Escenario: Buscar un producto usando su nombre
    Dado que hay un producto activo llamado "Taza"
    Cuando el visitante busca "Taza"
    Entonces los resultados incluyen el producto "Taza"

  @HU-04 @CA-04.2
  Escenario: Filtrar por categoría
    Dado que "Taza" pertenece a "Hogar" y "Balón" pertenece a "Accesorios"
    Cuando el visitante filtra por "Hogar"
    Entonces aparece "Taza"
    Y "Balón" no aparece

  @HU-04 @CA-04.3
  Esquema del escenario: Ordenar por precio
    Dado que hay tres productos activos con precios de 10, 20 y 30 MXN
    Cuando el visitante elige el orden "<orden>"
    Entonces ve los precios en la secuencia "<secuencia>"

    Ejemplos:
      | orden       | secuencia  |
      | ascendente  | 10, 20, 30 |
      | descendente | 30, 20, 10 |

  @HU-04 @CA-04.1 @CA-04.2 @CA-04.3 @CA-04.4
  Escenario: Combinar nombre, categoría y precio
    Dado que hay dos productos llamados "Tenis" en "Accesorios" a 150 y 90 MXN
    Y que hay otro "Tenis" en "Hogar" a 50 MXN y una "Gorra" en "Accesorios" a 60 MXN
    Cuando el visitante busca "Tenis", filtra por "Accesorios" y ordena por precio ascendente
    Entonces aparecen exactamente los dos productos "Tenis" de "Accesorios"
    Y sus precios son 90 y 150 MXN, en ese orden

  @HU-04 @CA-04.4
  Escenario: Buscar y ordenar laptops de Computación en el seed
    Dado que el catálogo contiene los productos activos del seed
    Cuando el visitante busca "Laptop", filtra por "Computación" y ordena por precio ascendente
    Entonces aparecen "Laptop Nébula 14" y "Laptop Titán 16", en ese orden

  @HU-04 @CA-04.5
  Escenario: Informar que la búsqueda quedó vacía
    Dado que ningún producto activo se llama "ProductoInexistente"
    Cuando el visitante busca "ProductoInexistente"
    Entonces aparece "No encontramos productos para tu búsqueda"
    Y no se muestra ninguna tarjeta de producto
```

### 5.3 HU-05 · Detalle y cantidad

```gherkin
# language: es
Característica: Detalle de producto y alta al carrito

  @HU-05 @CA-05.1
  Escenario: Mostrar los seis datos del detalle
    Dado que "Taza" tiene descripción "Cerámica", cuesta 120 MXN y pertenece a "Hogar"
    Y que tiene una imagen y dispone de 8 unidades
    Cuando el visitante abre su detalle
    Entonces ve el nombre "Taza", la descripción "Cerámica", el precio de 120 MXN y la categoría "Hogar"
    Y ve al menos una imagen y las 8 unidades disponibles

  @HU-05 @CA-05.2
  Esquema del escenario: Alertar cuando quedan pocas unidades
    Dado que "Taza" tiene <stock> unidades disponibles
    Cuando el visitante abre su detalle
    Entonces aparece "¡Últimas unidades!"

    Ejemplos:
      | stock |
      | 1     |
      | 5     |

  @HU-05 @CA-05.3 @RN-05
  Esquema del escenario: Agregar una cantidad permitida desde el detalle
    Dado un cliente autenticado con el carrito vacío
    Y que "Taza" tiene 10 unidades disponibles
    Cuando agrega <cantidad> unidades de "Taza" desde su detalle
    Entonces el carrito contiene <cantidad> unidades de "Taza"

    Ejemplos:
      | cantidad |
      | 1        |
      | 10       |

  @HU-05 @CA-05.3 @RN-05
  Esquema del escenario: Rechazar una cantidad fuera del rango permitido
    Dado un cliente autenticado con el carrito vacío
    Y que "Taza" tiene 20 unidades disponibles
    Cuando intenta agregar <cantidad> unidades de "Taza" desde su detalle
    Entonces el carrito sigue vacío

    Ejemplos:
      | cantidad |
      | 0        |
      | 11       |

  @HU-05 @CA-05.3 @RN-05
  Escenario: Rechazar una cantidad que supera el stock
    Dado un cliente autenticado con el carrito vacío
    Y que "Taza" tiene 5 unidades disponibles
    Cuando intenta agregar 6 unidades de "Taza" desde su detalle
    Entonces el carrito sigue vacío
```

## 6. Datos de frontera y preparación

Los resultados de esta tabla provienen de Lab 06. Los criterios fijaron los resultados esperados antes de contrastarlos con la API. Las pruebas de paginación buscan un prefijo común y comparan los IDs de todas las páginas con los IDs de los productos activos que creó el fixture. [Estrategia de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/estrategia.md) · [Pruebas de frontera de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/tests/data/test_frontera_api.py)

| Regla | Valor | ¿Válido? | Resultado esperado | Resultado de la API |
|---|---|---|---|---|
| CA-03.2, CA-03.4 | 0, 19 o 20 productos activos | Sí | Una página de 0, 19 o 20 resultados, respectivamente, que excluye el inactivo del total y de los elementos. | Coincide. |
| CA-03.2, CA-03.4 | 21 productos activos | Sí | Páginas de 20 y 1 con cada activo una sola vez. | Coincide. |
| CA-03.2, CA-03.4 | 41 productos activos | Sí | Páginas de 20, 20 y 1 con todos los activos y sin duplicados. | Coincide. |
| CA-03.2 y OpenAPI | Página 0 con 21 productos activos | No | HTTP 422 en el parámetro `page`. La numeración comienza en 1. | Coincide. |
| CA-05.2 | Stock 0 | Sí | HTTP 200 y `low_stock: true` según la lectura literal de CA-05.2. | HTTP 200, `available: false` y `low_stock: false`. `xfail` en Lab 06. |
| CA-05.2 | Stock 1, 4 o 5 | Sí | HTTP 200 y `low_stock: true`. | Coincide. |
| CA-05.2 | Stock 6 | Sí | HTTP 200 y `low_stock: false`. | Coincide. |
| CA-04.1 | `Taza Frontera B` | Sí | HTTP 200 y el ID del producto de ese nombre. | Coincide. |
| CA-04.1 | `Vaso Frontera B` | Sí | HTTP 200 y lista vacía. El nombre no existe. | Coincide. |
| CA-04.1 | `Cerámica Frontera B` | Sí | HTTP 200 y lista vacía. El término está solo en la descripción. | Coincide. |

En Lab 05, el fixture web del aviso de stock creó un producto activo en Hogar con 3 unidades, precio de 120 MXN y nombre único mediante `uuid4()`. Usó `/api/test/seed` en el mismo servidor de Playwright y abrió el producto mediante el ID devuelto. Crear un producto por prueba evita que compras previas alteren sus existencias. La ejecución de `test_fixture_propio.py` en Chromium registró una prueba aprobada. La integración incorpora el fixture ejecutable con un nombre fijo en la base reiniciada y comprueba tanto tarjeta como detalle. [Fixture actual](../tests/web/test_fixture_propio.py) · [Entrega del módulo 3](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/a1a877cafde99f28c34c57d1d58b39260a2cba15/integradora/entrega_.md)

### 6.1 Desafío de registro

En Lab 06, `generar_invalidos(42)` cambia un solo campo de cada uno de tres clientes base y mantiene la confirmación de contraseña igual a la contraseña enviada. La semilla 42 reproduce los datos y la 43 los cambia. La prueba fija la fecha de registro al mismo día de referencia que usa el generador. [Estrategia de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/estrategia.md)

| Regla | Variante inválida | Resultado esperado | Resultado de la API |
|---|---|---|---|
| CA-01.4, RN-02 | `SoloLetras`, de longitud válida y sin dígitos | HTTP 400 y error solo en `password`. | Coincide. |
| CA-01.5, RN-03 | Nacimiento el 18 de noviembre de 2026, fecha de referencia del generador | HTTP 400 y error solo en `birth_date`. | Coincide. |
| CA-01.3 | Correo sintético sin `@` | HTTP 400 y error solo en `email`. | Coincide. |

Ninguna de las variantes inválidas devolvió token. Los tres clientes base devolvieron HTTP 201. Las dos ejecuciones completas de `pytest tests/data` de Lab 06 registraron, cada una, 33 casos con 32 aprobados y un fallo esperado por stock cero. [Prueba de registro](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/tests/data/test_frontera_api.py)

## 7. Resultados y defectos

La integración local incorpora las pruebas de frontera de Lab 06 en `tests/data/test_frontera_api.py`. El caso de stock cero se registra como BUG-06 y conserva la lectura literal de CA-05.2. El historial de Lab 06 y de la rama base se mantiene con sus identificadores de origen. [Defectos](defectos.md) · [Salida de la integración](resultados_integracion.txt)

La corrida local guardada del 7 de diciembre de 2026 recolectó 116 casos y registró 107 aprobados, 5 omitidos y 4 fallos esperados. Las pruebas de catálogo del área B en API y web pasaron. Los casos Android de búsqueda y agotado quedaron omitidos porque Appium no estaba disponible. [Salida local de pytest](resultados_pytest.txt)

La captura del catálogo Android de Lab 07 muestra una búsqueda con un solo resultado y el mensaje «Producto agregado al carrito» para un producto disponible. [Captura del árbol Android](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/e481aa6d212b2eea17f4e67dc07af978fd437210/mobile/pantallas/catalogo_busqueda.xml)

| Hallazgo | Estado documentado | Evidencia |
|---|---|---|
| CA-05.2 · Detalle con stock cero | Lab 06 lo registró como BUG-01. La frontera integrada usa BUG-06 y `xfail` estricto. El contrato verifica disponibilidad falsa con cero. El aviso de CA-05.2 conserva su propia frontera estricta. La decisión sobre el aviso con cero sigue abierta. | [Defectos de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/defectos.md) · [Prueba local de detalle](../tests/api/test_area_b.py) |
| RN-05 · La API acepta 11 unidades | Identificado como BUG-01 en la prueba local y BUG-05 en Lab 06. Lab 06 registró HTTP 200 frente al HTTP 400 esperado. La web rechazó 11 en la corrida local. | [Fronteras locales](../tests/data/test_frontera_api.py) · [Defectos de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/defectos.md) |
| CA-03.3 · Control «Agregar» habilitado en Android para un agotado | La prueba de Lab 07 conserva un `xfail` estricto. La corrida local omitió la prueba por falta de Appium. | [Prueba Android de Lab 07](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/e481aa6d212b2eea17f4e67dc07af978fd437210/tests/mobile/test_catalogo_movil.py) · [Salida local](resultados_pytest.txt) |
| RNF-04 · Datos personales en error de dirección y logs | BUG-04. El reporte local registra la exposición en web y la revisión del código señala datos en logs. Lab 06 aporta una comprobación de respuesta y logs en API. | [Defecto local](defectos.md) · [Defectos de Lab 06](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/defectos.md) |

### 7.1 Rendimiento de catálogo

En las pruebas HTTP de un minuto, el listado alcanzó p95 de 18,89 ms (meta < 300 ms) y el detalle 7,32 ms (meta < 200 ms). Búsqueda alcanzó p95 de 556,52 ms con carga mixta (meta < 500 ms) y 554,48 ms en la corrida aislada (meta < 300 ms). Ambas corridas registraron 0 % de errores HTTP. En la medición con curl de `search=a`, la mediana fue de 553,575 ms sin orden explícito y 7,243 ms con `sort=price_asc`, con 34 coincidencias en ambas variantes. [Reporte de rendimiento](../perf/reporte_rendimiento.md)

RNF-01 fija menos de dos segundos para cargar las páginas de catálogo y carrito. Su verificación requiere medir ambas páginas en el navegador con las condiciones acordadas con negocio. [Requisitos del producto](../docs/requisitos.md) · [SLO propuestos](../perf/slo.md)

## 8. Ramas revisadas

| Rama | Material incorporado o verificado |
|---|---|
| `equipo-2` y `main` | Apuntan a la misma revisión. Contienen los BDD base de HU-03 a HU-05. [Estrategia base](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/4b899e39a4aff75cc405f996781f4106b5cc4e78/integradora/estrategia.md) |
| `lab-05-start-equipo-b` | Estrategia en plantilla. La entrega documenta el fixture web de stock y la revisión de API describe sus oráculos, validaciones de contrato y casos negativos. [Entrega](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/a1a877cafde99f28c34c57d1d58b39260a2cba15/integradora/entrega_.md) · [Revisión de API](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/a1a877cafde99f28c34c57d1d58b39260a2cba15/docs/revision_api_area_b.yml) |
| `lab-06-equipo-b-nov-25` | BDD base, fronteras de catálogo, desafío de registro, dos ejecuciones de datos y reporte de defectos. [Estrategia](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/b3322a344849f046510748a7fd963d530f484ef0/integradora/estrategia.md) |
| `lab-07-equipo-b-final-30nov` | Estrategia en plantilla. La suite Android aporta las pruebas de búsqueda y agotado. [Pruebas Android](https://github.com/LuisUribeAccenture/qa-commerce-lab-equipo2/blob/e481aa6d212b2eea17f4e67dc07af978fd437210/tests/mobile/test_catalogo_movil.py) |
