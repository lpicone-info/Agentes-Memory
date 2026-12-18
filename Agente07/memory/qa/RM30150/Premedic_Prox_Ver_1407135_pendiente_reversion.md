# RM30150 - Preparacion temporal RESTAURADA

Usuario: Pablo Fernandez, Google Chat users/100170041324700135276.
Confirmacion expresa: 17/12/2026 16:10:25 America/Argentina/Buenos_Aires.
Profile: Premedic_Prox_Ver. No afectar Ospecon ni otros profiles.

## Estado

RESTAURADO_Y_VERIFICADO el 17/12/2026, con confirmacion expresa de Pablo a las 16:33:51. NO HAY REVERSION PENDIENTE. Se ejecutaron las siete sentencias autorizadas en una transaccion y se verifico antes y despues del commit la igualdad completa con el respaldo de los tres parametros, la autorizacion y sus transiciones originales. Auditoria externa N, ambas URLs vacias, circuito de autorizacion NULL, sector actual 100. Eliminados sector QA 101, circuito QA 1 y transicion QA 1005. Antecedente original 3 preservado. API no invocada. Respaldo y auditoria conservados; contadores IDENTITY no reiniciados.
Objetivo: visibilidad del boton FK en Prestaciones 1407135, sucursal 1 - CASA CENTRAL.
La configuracion afecto globalmente a Premedic_Prox_Ver durante la prueba y ya esta restaurada.

Antecedente historico, ya revertido: actualizacion autorizada por Pablo 17/12/2026 16:20:03 para dar baja logica exclusivamente a la transicion sintetica 1005. Baja persistida 17/12/2026 16:21:00 y validacion local -1. Despues se completo la restauracion total indicada arriba. No volver a ejecutar las sentencias de reversion.

## Cambios y valores originales

- PARAMETROS_GENERALES, Presmed/General: Implementa_auditoria_externa N -> S.
- URL API FKD Login: cadena vacia -> https://qa-rm30150.invalid/login.
- URL API FKD Autorizacion Baja Adjunto: cadena vacia -> https://qa-rm30150.invalid/notifica/autorizacion.
- SECTORES: insertar 101 - QA RM30150 FKD, externo SE. No existia antes.
- CIRCUITOS: insertar 1, submodulo 1, prepaga 1, tipo P, nivel 0. No existia antes.
- AUTORIZACIONES 1/1407135: solamente id_circuito NULL -> 1. Baja, estado, motivo y sector actual sin cambios.
- AUDIT_AUTO_TRANSICIONES: insertar id 1005, destino 101, comentario explicito de antecedente sintetico QA. Se preservo la transicion preexistente.
- prs_obtener_auto_para_envio_farmakd_val_api devuelve valida=1 despues del commit.

## Respaldo y restauracion

Archivo binario SQLite de respaldo tecnico, sin credenciales:
memory/qa/RM30150/Premedic_Prox_Ver_1407135_20261217T161216.sqlite3

Tabla registro: claves antes, sql_aplicacion, reversion_pendiente, despues_precommit, resultado y contexto.
Contiene los valores originales completos de la autorizacion, tres parametros, transicion anterior, identificadores nuevos y las siete sentencias de reversion preparadas.
Integridad SQLite comprobada: ok.

Antes de restaurar: leer este respaldo, validar que los registros temporales no fueron modificados o referenciados por terceros y aplicar las confirmaciones exigidas para UPDATE/DELETE. No eliminar la transicion original. No usar un DELETE general por autorizacion. No ejecutar reversion automaticamente ni restaurar parametros de otras bases.
No presionar FK: URLs .invalid solo sirven para validar visibilidad, no para probar envios.
