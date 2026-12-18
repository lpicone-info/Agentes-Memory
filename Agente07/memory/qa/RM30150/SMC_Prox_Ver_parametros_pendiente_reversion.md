# RM30150 - SMC_Prox_Ver: preparacion temporal RESTAURADA

Usuario: Pablo Fernandez, users/100170041324700135276.
Confirmacion: 17/12/2026 16:48:03 America/Argentina/Buenos_Aires.
Estado: RESTAURADO_Y_VERIFICADO. Reversion confirmada por Pablo 17/12/2026 17:00:04 y ejecutada en una transaccion. NO HAY REVERSION PENDIENTE. Los tres parametros completos coinciden con el respaldo original despues del commit: auditoria externa N y ambas URLs cadenas vacias. Autorizaciones y transiciones no modificadas y coincidentes con el respaldo inicial. API no invocada. Respaldo y auditoria preservados. No volver a ejecutar los UPDATE de reversion.

## Alcance y valores originales

Solo dbo.PARAMETROS_GENERALES, sistema Presmed, modulo General, registros sin baja:

- Implementa_auditoria_externa: N -> S.
- URL API FKD Login: cadena vacia -> https://qa-rm30150.invalid/login.
- URL API FKD Autorizacion Baja Adjunto: cadena vacia -> https://qa-rm30150.invalid/notifica/autorizacion.

No se modificaron autorizaciones, circuitos, sectores ni transiciones. Se compararon completas las autorizaciones y transiciones testigo antes/despues del commit y no cambiaron.
Las Prestaciones 2048966, 2049121 y 2049123, sucursal 1 - CASEROS, devuelven valida=1 en dbo.prs_obtener_auto_para_envio_farmakd_val_api.
Solo se verificaron precondiciones de visibilidad: no se invoco API ni se comprobo la pantalla. No presionar FK; URLs .invalid no operativas.
La configuracion temporal fue global para SMC_Prox_Ver durante la prueba y ya esta restaurada.

## Respaldo y reversion

Respaldo tecnico SQLite sin credenciales, con integridad verificada:
memory/qa/RM30150/SMC_Prox_Ver_parametros_20261217T164843.sqlite3

Tabla registro: contexto, antes, sql_aplicacion, reversion_pendiente, validacion_precommit, estado_actual.
Contiene los valores completos previos de los tres parametros, autorizaciones/transiciones testigo y tres UPDATE exactos para restaurar N y URLs vacias.
Antes de restaurar: verificar que los valores temporales no hayan sido cambiados por terceros, mostrar los UPDATE exactos y solicitar la confirmacion exigida por las reglas. Restaurar solo SMC_Prox_Ver. No tocar Premedic_Prox_Ver: su preparacion anterior ya fue restaurada.
