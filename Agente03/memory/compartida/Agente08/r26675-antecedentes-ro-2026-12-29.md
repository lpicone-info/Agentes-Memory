# R26675 — antecedentes consultados para Ro

- Usuario: Rosana Cassandro, sender_id `users/108925026881386252770`.
- Fecha: 2026-12-29. Consulta con usuario Redmine rcassandro, solo lectura. No se consultaron bases ni fuentes para este pedido.
- Mientras se coordina restauración de CONSALUD TK6720, Ro pide buscar otros Redmines similares al R26675.

## R26675

Proyecto Presupuestos Mutual Rio IV. Tarea: Generación de múltiples expedientes de Honorarios en liquidaciones a Instituciones. Estado Se Necesita Más Información; asignado a Rosana. Última nota 19/10/2026: Ricardo Setti confirma que la necesidad sigue vigente, que usan códigos inventados para honorarios y generan errores, y que debe repasar/documentar el requerimiento. Ro dejó constancia de espera de detalles del cliente. No se encontraron relaciones explícitas cargadas en la respuesta del issue.

Alcance distintivo: una sola transacción; institución cobra copago total; identificación del efector por orden; distribución por importe o porcentaje a confirmar; al cerrar expediente institucional se generan automáticamente N expedientes de honorarios a profesionales, sin repetir copagos/topes/controles. Pendiente de definición y relevamiento. Es pedido evolutivo, no defecto confirmado.

## Antecedentes más cercanos

- R24871, Presupuestos Interno (UnoSalud y SOS). Separar honorarios y gastos en distintos prestadores y aplicar una sola vez el copago debita en cuenta. En Análisis; versión objetivo declarada 27.01.001. Relación explícita con R29065. Nota NB del15/11/2023 indica revisar relación con R24775. No demuestra generación automática de N expedientes. No afirmar que está entregado.
- R24775, Presupuestos Interno (Uno). Nuevo/Backlog. Alerta al liquidar misma prestación/fecha en otro expediente con distinto concepto; identificar complemento y no generar otro copago. Coincidencia parcial con controles, no autogeneración.
- R29065, Soporte SOS. Una autorización en dos expedientes produce duplicidad de copagos. Cerrado18/12/2025 porque AB indica que el desarrollo está en R24871, no por solución independiente entregada. Nota R24871 menciona ticket SOS5049; no se consultó ese ticket.
- R22860, Uno Salud. Cerrado, versión22.07.001. Antecedente de liquidar honorarios y gastos de una autorización de cirugía con efectores distintos. Nota24/08/2022 de Ro confirma prueba correcta y nota08/09/2022 indica entrega general. No genera automáticamente múltiples expedientes.

Conclusión limitada a Redmine: se encontraron coincidencias parciales, principalmente R24871; no duplicado completo identificado del R26675. Sugerir que AF contraste alcances antes de unificar o cerrar. No se crearon relaciones ni comentarios, ni se modificó estado.
