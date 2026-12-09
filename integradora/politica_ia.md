# Política de uso de IA en QA · Equipo B

> El borrador de S10 recoge límites observados en S06 y S08. Delimita propuestas autónomas, cambios que requieren revisión humana, datos excluidos y evidencia que debe acompañar las decisiones.

> Borrador para revisar y aprobar en la sesión 10 · Componente 11.

## La IA puede hacerlo sin revisión previa

- Sugerir riesgos, escenarios, datos sintéticos y preguntas para negocio a partir de requisitos compartibles.
- Resumir salidas de prueba sanitizadas y organizar hallazgos con su evidencia. Usamos solo entornos autorizados para las pruebas del laboratorio.

## La IA puede proponerlo, pero requiere revisión humana antes de aceptarlo

- Crear o modificar pruebas, fixtures, datos, scripts de carga, SLO, agentes y Skills.
- Proponer defectos, severidades, cambios de producto, marcas `xfail` o `skip` y ajustes del pipeline. El equipo decide con base en el requisito, el diff y una corrida verificable.

## La IA nunca debe hacerlo

- Inventar ejecuciones, resultados o referencias. Debilitar aserciones, copiar como esperado lo que devuelve la app o aumentar esperas para ocultar un fallo.
- Publicar reportes, aprobar cambios o modificar entornos y datos compartidos sin autorización del responsable.

## Datos que nunca se comparten con herramientas de IA

- Datos personales reales, secretos, contraseñas reales, tokens, llaves, tarjetas y registros de producción.
- Código o documentos restringidos en herramientas no autorizadas. Preferimos datos del generador, dominios reservados y extractos sanitizados.

## Cómo verificamos el trabajo de la IA

1. Vinculamos cada expectativa con un requisito, un contrato o un fixture controlado.
2. Revisamos el diff y ejecutamos las pruebas aplicables. Guardamos comando, alcance, resultados, código de salida y evidencia de cualquier caso omitido o esperado.
3. Clasificamos los fallos según su causa y corregimos afirmaciones sin evidencia. Registramos en la bitácora el encargo, la propuesta y la verificación.

## Métricas para saber si nos está ayudando

- Minutos de preparación, revisión y retrabajo por tarea.
- Hallazgos confirmados sobre hallazgos reportados. Pruebas aceptadas con requisito y evidencia sobre pruebas propuestas.
- Fallos de aserción o alcance detectados en revisión y casos inestables antes y después de un cambio.
