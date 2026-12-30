# Seguimiento TK 6711 — Premedic — Adjuntos de situación terapéutica

- Interlocutora: Rosana Cassandro (Ro).
- Google Chat: users/108925026881386252770.
- Fecha: 28/12/2026, America/Argentina/Buenos_Aires.
- Pedido explícito 14:54: conservar el historial para retomar según la respuesta del cliente.
- Estado al 29/12/2026: caso exacto localizado en la nueva copia; falta apertura desde el puesto y validación de descarga. NO declarar resuelto. Se conserva debajo el análisis histórico del 28/12.
- Clasificación: error de apertura de adjuntos; causa del caso nuevo todavía no confirmada.

## Tickets y entrega

- TK 6711: «Reabro TK #6691. Problema con versión 008 - Situacion terapeutica».
- TK 6691: antecedente por imposibilidad de visualizar documentación de situación terapéutica tras actualización.
- R30779: «[POS ENTREGA 25.08.001] Adjuntos Hist. Situación Terapéutica - No abren adjuntos sin ID_ARCHIVO».
- El historial de R30779 registra dos etapas: Solución_1 inicial y Solución_2 con correcciones adicionales de ABM. La entrega final consta de una PBD: ccomun.pbd.
- R30779, nota 285134 del 11/12: autoriza el complemento Solución_2. Nota 285838 del 22/12: Ro registra que remitió Solución_2 zipeada a PREMEDIC por TK 6691, tal como se le indicó.
- TK 6691, comentario 45122: entrega expresa para instalar SOBRE 25.08.001; recomienda prueba en Test antes de producción. No se autoriza usar esa PBD en 25.03.006.
- No hay evidencia de que Ro haya seleccionado una solución equivocada.

## Evidencia del TK 6711

- Descripción: nuevamente no pueden visualizar documentación de ST y esto impide autorizar pedidos.
- Dos adjuntos declarados: 10749 y 10750; ambos descargados e inspeccionados el 28/12.
- Captura 10749: Presmed muestra 25.08.001; historia 21003, adjunto 1, PDF; alta visible del adjunto 23/12/2026.
- Captura 10750: Adobe informa que no pudo abrir el PDF porque no es un tipo de archivo admitido o está dañado.
- Ese mensaje NO prueba que el PDF original esté corrupto: también es compatible con una descarga vacía, incompleta o con contenido de error. Es hipótesis, no causa confirmada.
- No deducir el mecanismo de almacenamiento (binario/API) solamente de la fecha del adjunto.
- En nuestra copia autorizada Premedic_prod, DB_NAME() = Premedic_Prod, no se encontraron la historia 21003 ni sus adjuntos. No atribuirle otros datos ni afirmar reproducción de ese caso exacto.

## Inconsistencia de versión

- Campo de versión del TK 6711: 25.03.006, confirmado de nuevo por API a las 14:35 aproximadamente.
- Encabezado de la captura del MISMO ticket: 25.08.001.
- Requisito de la entrega TK 6691: 25.08.001.
- Conclusión: hay inconsistencia entre el formulario y la evidencia visual; no demuestra que el parche haya sido aplicado sobre una versión incorrecta. Debe confirmar Sistemas la instalación efectiva.

## Instalaciones y comparación realizada

- Ro inicialmente indicó una carpeta local Windows en su escritorio, no accesible desde las herramientas disponibles. No afirmar haber accedido a ella.
- Luego compartió A:\rcassandro\25.08.001 entregado a clientes, accesible en /mnt/Agentes/rcassandro/25.08.001 entregado a clientes.
- A las 14:21 indicó que esa entrega fallaba y NO tenía aplicada la PBD. No confundir esa prueba sin parche con una falla del parche ya instalado por el cliente.
- Comparación de binarios con la copia registrada de estandar-trunk: 131 comparables, 110 iguales, 21 distintos y 7 sin equivalente local. Esas diferencias no demuestran causalidad.
- prestaciones.exe resultó idéntico. ccomun.pbd e infomailer_objetos_compartidos.pbd diferían, entre otras bibliotecas.
- No se recomendó copiar todas las PBD de trunk ni se hizo un reemplazo masivo.

### Identidad exacta de ccomun.pbd

- Original de la entrega: 2.094.592 bytes; SHA-256 f70536628275f59478f36ce318063de2088e6e38c2606abb01747fa12ea7d40b. Coincide con trunk histórico r85189, reintegración del 04/11/2026.
- Solución_2: 2.095.616 bytes; SHA-256 8dee07e7440a84e6751e923646a2eefc982eb180ce3c21fea32231003f36cb4a. Coincide con trunk histórico r85521 y con ccomun.pbd de la copia local comparada.
- No afirmar igualdad con cualquier trunk actual: el historial remoto mostró otra modificación de ccomun.pbd en r85615 por R28720, distinto asunto.
- A las 14:27 Ro informó que dejó la nueva PBD. Se verificó por SHA-256 que ccomun.pbd en la carpeta compartida era exactamente Solución_2; la original estaba respaldada como ccomun_cliente.pbd, con el hash original.
- Los cambios de PBD los realizó Ro. El agente solamente leyó y verificó; no copió ni reemplazó archivos del cliente.

## Análisis estático de fuentes

- Rama autorizada 25.08: https://srv-infosvn.infomedical.com/svn/Infomedical/trunk.
- Copia local de revisiones mixtas: ccomun.pbd r85584 (última modificación r85521); fuentes consultados con revisión de trabajo r85615.
- wr_st_attach_abm.srw: el original r85189 deja ls_binario = 'N' y deriva todos los adjuntos al circuito API. La corrección comprueba si id_archivo es nulo y usa el mecanismo binario histórico en ese caso. Último cambio del objeto r85520; compilado R30779 r85521.
- La ventana pertenece a ccomun.pbd, según ccomun.pbg.
- La descarga API invoca nvo_sube_adjunto.of_baja_adjunto, de infomailer_objetos_compartidos.pbd. El método original de descarga resultó sin cambios entre el histórico y el fuente consultado. Existe otro método validado incorporado por R30658, pero la ventana de ST analizada sigue llamando al original. No afirmar que R30658 sea una dependencia faltante que solucione este caso.
- El método original no valida el estado HTTP antes de escribir/abrir el archivo; es un riesgo observado, no causa demostrada del TK 6711.
- No hubo svn update, commit, modificación de código, cambios de datos ni publicación en tickets o Redmine.

## Resultado de prueba comunicado por Ro

- A las 14:33 Ro: «con esa pbd lo abrio», con captura de la historia 20962, adjunto 1.
- Se reconoce como apertura exitosa reportada por Ro para el adjunto ensayado, con la PBD verificada. La captura muestra la ventana del adjunto; no sustituye una inspección autónoma del contenido PDF por el agente.
- La historia 20962 de nuestra prueba NO es la historia 21003 del cliente. No declarar el TK 6711 resuelto ni afirmar que se probó el mismo documento del cliente.
- Para confirmar apertura debe verificarse también que se vea el contenido correcto, no solo ausencia de error.

## Respuesta sugerida al cliente (14:36; no consta su publicación)

Buen día, Julieta:
Probamos la solución entregada y pudimos abrir un adjunto que antes no se visualizaba. Nos falta confirmar el caso que nos enviaste.
El ticket indica versión 25.03.006, pero la captura muestra 25.08.001, que es la versión para la que se entregó la solución.
¿Podrían pedirle a Sistemas que confirme la versión utilizada y que la solución esté aplicada en la instalación desde la que trabajan? Luego, cerrar completamente Presmed, volver a ingresar y probar nuevamente el adjunto informado.
Si continúa el inconveniente, avísennos para seguir revisándolo con prioridad.

## Qué contrastar al recibir respuesta

1. Versión e instalación real usada por el puesto afectado; distinguir el dato del formulario del encabezado y los binarios efectivos.
2. Confirmación de Sistemas de la aplicación de Solución_2 en esa instalación; fecha/nombre no bastan para demostrar identidad de contenido.
3. Reinicio completo de Presmed y repetición de la historia 21003, adjunto 1, con el resultado y contenido correctos.
4. Si persiste con la PBD correcta, diferenciar adjunto histórico en datos de adjunto con id_archivo; validar recuperación, contenido descargado y configuración efectiva. No dar por corrupto el original ni por culpable una biblioteca distinta sin evidencia.
5. No pedir restauración del cliente ni autorizar cambios de configuración, datos o bibliotecas adicionales por inferencia.

Este registro es seguimiento conversacional solicitado por Ro, no un recordatorio automático ni una resolución del caso.

## Actualización 29/12/2026, consulta solicitada por Ro a las 14:13

- Perfil consultado: Premedic_Prod. DB_NAME() confirma Premedic_Prod; zz_sistema.version = 25.08.001. Última restauración registrada en msdb: 29/12/2026 09:33:31.207.
- Ahora SÍ existe historia 21003: entidad1, contrato21692295, integrante01, situación END; vigente. Fecha/alta23/12/2026. Auditoría de alta23/12/2026 17:09:48, usuario dsantoro. No confundir con la prueba antigua20962.
- Adjunto1 vigente: MARTINELLI, KARINA LETICIA.pdf, tipo5, usuario dsantoro, alta23/12/2026 17:10:40.497. `id_archivo` = `1798056640106241844931460956878406035453420005798701.pdf`. `datos` es NULL. El mismo identificador aparece una sola vez en SITU_HISTORIAS_ATTACH.
- Historia20962/adjunto1 sigue siendo binaria: id_archivoNULL, datos3159247bytes con firma PDF. Por tanto, la apertura satisfactoria del28/12 no valida el circuito externo de21003.
- Carpeta compartida de prueba sigue con ccomun.pbd SHA256 `8dee07e7440a84e6751e923646a2eefc982eb180ce3c21fea32231003f36cb4a`, idéntica a Solución_2. No se reemplazó ningún archivo. Esto no prueba qué biblioteca tiene cargada cada puesto del cliente.
- Se releyó TK6711 completo: dos adjuntos10749/10750 y tres imágenes embebidas en comentario45255, todos descargados e inspeccionados temporalmente. Solo hay esa respuesta pública previa; persiste campo25.03.006 frente a captura25.08.001. No respuesta posterior del cliente en la consulta.
- La configuración de Presmed/General usa URL API Adjuntos y URL WEBROWSER Adjuntos vacía; por tanto, la apertura21003 usa descarga API. El fuente construye ruta por SQLCA.Database/situHistorias/Histo/21003/id_archivo.
- Se intentó únicamente la operación de lectura `/download` documentada por el código, con el fullPath exacto derivado de la base. Tanto la URL literal construida por la aplicación como la variante sin doble barra dieron ConnectTimeout desde el entorno del agente. No se obtuvo HTTP, bytes ni PDF. Esto NO prueba caída desde el puesto del cliente, URL incorrecta ni PDF corrupto. No hubo cargas, bajas ni cambios de parámetros.
- Observación técnica: el método of_baja_adjunto utilizado por la ventana no comprueba retorno/estadoHTTP antes de guardar y abrir el cuerpo. Es compatible con el mensaje de Adobe si se recibe contenido de error, pero sigue siendo hipótesis, no causa confirmada. No presentar R30658 como solución/dependencia demostrada.
- Siguiente prueba GUI de Ro: abrir desde la instalación de prueba con Solución_2, consultar afiliado21692295/01, historia21003, clip de adjuntos, doble clic al adjunto1 Historias Varios; no guardar autorizaciones nuevas, modificar, dar de baja ni readjuntar. Enviar captura del resultado. Si falla, analizar el archivo realmente descargado y conectividad desde ese puesto antes de tocar PDF/PBD/configuración.
- Rama25.08: trunk, raíz85584 y fuentes wr_st_attach_abm/nvo_sube_adjunto en revisión de trabajo85615; sin update.
