> El Lab 8.2 consolida los hallazgos de los revisores de oráculos, esperas y datos. Las líneas corresponden al archivo importador en la revisión original y los hallazgos repetidos se agruparon.

Los tres revisores terminaron. Consolidé **6 hallazgos** en [ejemplos/conftest.py](ejemplos/conftest.py). Las líneas de la tabla corresponden a las importaciones de las fixtures. La revisión fue estática y no modifiqué archivos.

| Prueba | Línea | Problema | Revisor | Severidad |
|---|---:|---|---|---|
| Pruebas que soliciten `api` y `api_ana` juntas | 2 | Las dos fixtures comparten el cliente HTTP. Cuando `api_ana` añade la cabecera `Authorization`, `api` también queda autenticado como Ana. Los ejemplos actuales las usan por separado. | `rev_datos` | Media |
| Todas las pruebas de ejemplo (`servidor`) | 3 | El puerto se libera antes de que Uvicorn lo ocupe. Si en ese intervalo otro proceso toma el puerto y responde a `/api/health`, las pruebas pueden conectarse al servidor equivocado. | `rev_esperas` | Media |
| Todas las pruebas de ejemplo (`servidor`) | 3 | Con `QACL_TEST_ENDPOINTS=0`, el sondeo de `/api/health` da por listo el servidor, pero el reinicio obligatorio devuelve 404 y bloquea la preparación. | `rev_datos` | Media |
| Todas las pruebas de ejemplo (`servidor`) | 3 | Si Uvicorn termina durante el arranque, la fixture descarta su salida y continúa sondeando. Si las conexiones se rechazan de inmediato, tarda unos 10 segundos en reportar un error genérico. | `rev_esperas` | Baja |
| Todas las pruebas de ejemplo (`servidor`) | 3 | Al cerrar la sesión, la base SQLite temporal queda en disco con los datos que dejó la última prueba. | `rev_datos` | Baja |
| Pruebas que usan `api` o `api_ana` | 2 y 4 | `reiniciar_app` se ejecuta automáticamente y `api` vuelve a reiniciar la misma base. Cada prueba de API que se ejecuta espera dos reinicios síncronos. | `rev_esperas`, `rev_datos` | Baja |

El único hallazgo compartido fue **el doble reinicio de la base de datos**. `rev_oraculos` no reportó hallazgos porque el archivo solo importa fixtures y no contiene aserciones sobre los resultados de las pruebas.