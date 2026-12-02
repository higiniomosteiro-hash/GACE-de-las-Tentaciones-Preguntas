# Continuidad de la auditoría integral de GACE

Rama de trabajo `v7-auditoria-integral-calidad`. Cierre documental del 2 de diciembre de 2026.

Las **4.104 preguntas activas** de la [cola](cola.json) tienen dos lecturas y un resultado definitivo. Los **110 lotes** están consolidados. El último es el [110](resultados/110.json), que termina en el ID **900419**. Quedan **0 preguntas por revisar** y **0 lotes por conciliar**.

El resultado es de **3.937 aprobadas** (320 sin modificaciones y 3.617 modificadas) y **167 bloqueadas pendientes de resolución**. Si se retoma el trabajo, el punto de partida es el documento de bloqueos y la ficha de doble revisión enlazada para cada ID. Las propuestas de resolución están documentadas y siguen pendientes de aplicación.

## Archivos de cierre

| Archivo | Contenido |
| --- | --- |
| [INFORME-FINAL.md](INFORME-FINAL.md) | Totales, hallazgos por tipo, desglose por materia, cambios por lote y fuentes |
| [BLOQUEOS.md](BLOQUEOS.md) | 167 fichas con ID, problema, referencias, propuesta de resolución y enlace a las dos lecturas |
| [resultados/](resultados/) | 110 lotes con un resultado definitivo y huella SHA-256 por pregunta |
| [cola.json](cola.json) | Orden de revisión y referencias a los bancos de partida |
| [verificar.cjs](verificar.cjs) | Comprobación reproducible de cobertura, identidad, claves e integridad |

## Commits del cierre

| Hito | Commit |
| --- | --- |
| Punto de reanudación. Lote 107 consolidado y lecturas guardadas | [`f0febb7`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/f0febb7b97c31337628a0e99fc6356bd22e774d1) |
| Lote 108. Convocatoria y desarrollo de procesos selectivos | [`f96ba3b`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/f96ba3bb396f77a9b57428d600b2808a6f87bcfe) |
| Lote 109. Nombramiento, toma de posesión y renuncia | [`5c701d7`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/5c701d7e660178710d20e803a220bb661e6ff289) |
| Lote 110. Jubilación, inhabilitación y rehabilitación | [`6686f06`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/6686f06b8801d0706010fde71eaddbf9ef83704f) |
| Informe final y documento de bloqueos | [`f02256c`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/f02256c293263be6f5c0055091917bb1c2b667cf) |

[Historial de este registro](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commits/v7-auditoria-integral-calidad/auditorias/integral-calidad/SEGUIMIENTO.md)

## Verificación

`node auditorias/integral-calidad/verificar.cjs` contabiliza **5.124 registros**, de los cuales **4.104** están activos. Devuelve **0 pendientes** y **0 errores de integridad**. El indicador `completa` sigue en `false` y el comando devuelve código 1 por los **167 bloqueos** que impiden certificar el banco. Los identificadores, el orden, la clave literal, su posición y los demás campos protegidos se verificaron frente al banco de partida.
