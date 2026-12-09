> El Lab 8.1 registra la clasificación del analista, el cambio de automatización, el veredicto del revisor y la corrida de la suite nocturna. Los identificadores históricos se explican al final.

El revisor **aprobó el diff sin cambios solicitados**. La ejecución final de pytest terminó con código `0`, con dos pruebas aprobadas y un fallo esperado por `BUG-01`, que sigue abierto.

### Tabla del analista

| Prueba | Clasificación | Evidencia y requisito | Acción indicada |
|---|---|---|---|
| `test_error_de_direccion_sin_datos_personales` | Defecto del producto | Falló en 2 de 2 ejecuciones aisladas. El checkout rechazó el código postal `640` y mostró el nombre y el teléfono de la cuenta ficticia. RNF-04 exige omitir datos personales de los errores y CA-10.2 exige un código postal de cinco dígitos. | Conservar las aserciones, aplicar `xfail` estricto y registrar `BUG-01`. |
| `test_subtotal_con_tres_teclados` | Defecto de la prueba | Falló en 2 de 2 ejecuciones aisladas. La prueba esperaba `$3,987.00`. Según CA-09.2, tres unidades a `$1,299.00` suman `$3,897.00`, el importe mostrado. | Corregir el importe esperado. |
| `test_total_tras_cambiar_cantidad` | Inestable | Pasó en 5 de 6 ejecuciones aisladas. El fallo leyó `$1,299.00` antes del recálculo. La espera fija era de 1,200 ms y el recálculo podía tardar casi 1,500 ms. El total esperado es `$2,598.00` según CA-07.4, CA-09.4 y RN-08. | Esperar el importe exacto con una aserción de Playwright. |

La ejecución inicial dio `2 failed, 1 passed, 2 warnings in 27.07s`. Para las repeticiones, el analista ejecutó cada caso por separado con el intérprete indicado.

### Cambios de automation

- Corrigió el subtotal esperado a `$3,897.00` y sustituyó la espera fija por `expect(carrito.total).to_have_text("$2,598.00")`. Conservó las aserciones de privacidad y añadió `xfail(strict=True, raises=AssertionError)` con referencia a `BUG-01`. [Pruebas nocturnas](tests/web/test_regresion_nocturna.py#L13)
- Registró `BUG-01` como abierto y de severidad alta. El reporte documenta lo observado en el navegador y atribuye al código el hallazgo sobre los registros. [Reporte de defectos](integradora/defectos.md#L9)

### Veredicto del revisor

**Aprobar.** El revisor verificó las aserciones, la marca estricta y la eliminación de la espera fija. `git diff --check` pasó. El encargo modificó dos archivos. Los ocho activos de `mobile/` que aparecen en el diff contra `main` ya estaban en el commit `c3ab196`. No se encontró un `AGENTS.md` aplicable.

### Salida de pytest del revisor

Se desactivó la caché por las advertencias de permisos de la ejecución inicial.

```powershell
& ../qa-commerce-lab/.venv/Scripts/python -m pytest -p no:cacheprovider tests/web/test_regresion_nocturna.py
```

```text
collected 3 items

tests\web\test_regresion_nocturna.py x..                                 [100%]

======================== 2 passed, 1 xfailed in 27.60s ========================
```

En la revisión posterior, el defecto de privacidad recibió el identificador `BUG-04`. El identificador `BUG-01` ya se usaba para el límite de cantidad del carrito (RN-05). [Reporte de defectos](integradora/defectos.md)
