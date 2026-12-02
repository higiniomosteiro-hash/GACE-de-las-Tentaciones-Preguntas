# Continuidad de la auditoría integral de GACE

Rama de trabajo `v7-auditoria-integral-calidad`. Cierre documental del 2 de diciembre de 2026.

[Base oficial de contenidos y estado de publicación](#base-oficial-de-contenidos-de-gace)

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

## Base oficial de contenidos de GACE

Por decisión del responsable del proyecto, el banco resultante de la auditoría integral es la base designada para contenidos de GACE de las Tentaciones. Para cualquier ampliación, la única base autorizada será esa versión auditada una vez publicada y verificada en `v7-contenidos`. Los bancos históricos, los archivos ZIP y las copias incluidas en versiones anteriores de las aplicaciones se conservan como antecedentes y quedan excluidos como punto de partida. La publicación y verificación del banco auditado son el requisito previo para iniciar ampliaciones.

### Estado de publicación y rutas

La publicación definitiva está detenida por los controles de compatibilidad. `v7-contenidos` sirve todavía el commit `065c06b8364d9f9c70d6e0789db9367ffc1d3c1f`, con **4.104 activas**, **1.020 inactivas** y **5.124 registros**. Ese commit queda como referencia de recuperación. Los dos contenidos servidos por GitHub coinciden con el commit. [Producción y referencia de recuperación](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/065c06b8364d9f9c70d6e0789db9367ffc1d3c1f)

El candidato local parte del cierre `43448f8155ca9d360e7360ab4353aa708ef1f091` y de esa producción. Conserva las 2.120 reescrituras coincidentes, incorpora otras 1.497 y marca los 167 IDs autorizados con `inactive: true`. El commit definitivo de publicación está pendiente. [Cierre de la auditoría](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/43448f8155ca9d360e7360ab4353aa708ef1f091)

| Ruta oficial en `v7-contenidos` | Activas candidatas | Inactivas candidatas | Total |
| --- | ---: | ---: | ---: |
| [`auditorias/questions-v7-candidate.json`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/blob/v7-contenidos/auditorias/questions-v7-candidate.json) | 3.530 | 1.175 | 4.705 |
| [`auditorias/defensor-v7-audit.json`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/blob/v7-contenidos/auditorias/defensor-v7-audit.json) | 407 | 12 | 419 |
| **Total** | **3.937** | **1.187** | **5.124** |

Las huellas SHA-256 de los dos archivos candidatos, en ese orden, son `38e7351fefe5a5d6f0b03086dd591e0cbcc965e4cb2feb5622cc0fc56ba7c639` y `8cc315430023950afdd49ed1ab8348638dbdc70c2a298402b08f4cd33a813c8e`.

### Impedimentos detectados en el cliente anterior

- En Android, el simulacro completo inicia la selección a partir de los archivos empaquetados. Al reproducir su filtro con el código y los archivos del commit `9b8676937988781e3b25a226e5f8430c392d4832`, quedan **61 de los 167 IDs** en su conjunto de 1.191 preguntas elegibles. La bandera en GitHub no cambia ese conjunto. [Código del simulacro completo](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones/blob/9b8676937988781e3b25a226e5f8430c392d4832/app/src/main/java/es/gace/plazos/FullExamActivity.java#L55-L63)
- El examen de `ue-reforma` quedaría con **24 de las 25 preguntas requeridas** al retirar los IDs 243 y 255. Android usa su lista explícita y rechaza el inicio si no se alcanza el cupo. [Programa en producción](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/blob/065c06b8364d9f9c70d6e0789db9367ffc1d3c1f/hoy-estudiamos/programa.json) · [Control de cupo en Android](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones/blob/9b8676937988781e3b25a226e5f8430c392d4832/app/src/main/java/es/gace/plazos/MainActivity.java#L685-L694)
- La validación en iPhone de la versión efectivamente desplegada sigue pendiente. La comprobación de los dos JSON y de las claves de progreso en Android acredita compatibilidad estructural. La conservación visible de estadísticas, trofeos y rankings requiere comprobar las versiones de ambos clientes con progreso previo.

### Candidato de contenidos y actualización Android para validación

El candidato de contenidos está guardado en la rama `v7-contenidos-candidato-auditado`, en el commit `f2d0cbbb8d03216626dfa78dd1392f4ad043b400`. Incluye los dos bancos de la tabla y el único ajuste en `hoy-estudiamos/programa.json`, de 25 a 24 en `ue-reforma`. Se verificaron los tres archivos servidos por GitHub, los 167 IDs de baja y los cupos de las 30 fichas. Contiene **3.937 activas, 1.187 inactivas y 5.124 registros**. [Candidato de contenidos](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/f2d0cbbb8d03216626dfa78dd1392f4ad043b400)

La APK Android privada 714 se compiló desde la rama `v7-candidata-banco-auditado`. El simulacro completo usa la última copia válida y un respaldo auditado sin conexión. El programa y el banco de la prueba apuntan al mismo commit candidato. Se verificaron la firma, el paquete y el incremento desde la versión 713. Pasaron cinco pruebas JVM. La prueba de exclusión ejecutó el selector del simulacro completo con las 167 bajas y ninguna entró en la selección. La prueba de instalación e instrumentación con datos sintéticos quedó sin completar. El emulador sin aceleración no completó la inicialización de Android y el instalador del sistema rechazó incluso la APK 713 de referencia durante ese arranque. La suite de instalación e instrumentación está preparada en la rama privada. El paquete, el certificado y el incremento de versión se verificaron directamente en ambos binarios. [Código de la candidata](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones/commit/a28d9b9747608e576ef45189db270107d684609a)

**Validación real de Android.** El responsable del proyecto confirmó el 2 de diciembre de 2026 que instaló la APK 714 encima de la 713 en su Android personal. Conservó sus datos, puntuaciones, progreso y trofeos y confirmó un funcionamiento general satisfactorio.

La publicación definitiva en `v7-contenidos` se completó el 2 de diciembre de 2026 con autorización expresa del responsable (véase cierre de publicación al final). La prueba específica en Safari de iPhone permanece pendiente. Se mantiene la referencia de recuperación `065c06b8364d9f9c70d6e0789db9367ffc1d3c1f`. [Producción actual](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/065c06b8364d9f9c70d6e0789db9367ffc1d3c1f)

### Reglas de conservación del progreso

- Conservar cada registro en su banco y posición, su ID, el literal y el índice de su respuesta correcta, así como los demás campos de identidad y clasificación. Añadir preguntas al final del tramo que corresponda sin desplazar registros anteriores ni reutilizar IDs.
- Conservar las claves históricas por índice del banco principal de Android y las claves por ID de la ampliación. En iPhone, conservar las claves por ID, el perfil almacenado y su persistencia. La retirada lógica excluye la pregunta de nuevas selecciones y conserva los datos históricos de progreso, aciertos, fallos, estadísticas, trofeos, puntos, seudónimo y rankings.
- Mantener la referencia al último estado de producción, comprobar la recuperación con el cliente que ya descargó el banco y preservar las bajas definitivas al restaurar contenidos. El validador de Android rechaza un banco que reactive IDs marcados como inactivos en la caché. [Validador remoto de Android](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones/blob/9b8676937988781e3b25a226e5f8430c392d4832/app/src/main/java/es/gace/plazos/QuestionUpdateService.java#L84-L104)

### Bajas definitivas autorizadas

Estos **167 IDs** deben llevar `inactive: true` al publicar el candidato y permanecer inactivos en las ampliaciones y restauraciones posteriores. Comprobar la lista completa contra los dos bancos antes de cada publicación. La lista registra la decisión definitiva de retirada, aplicada en producción el 2 de diciembre de 2026. [Motivos y ficha por ID](BLOQUEOS.md)

```json
[
  35, 45, 47, 57, 91, 93, 133, 159, 166, 167, 179, 229, 243, 255, 357, 513, 553, 661, 681, 718,
  719, 739, 746, 756, 774, 860, 954, 971, 1030, 1095, 1153, 1154, 1198, 1213, 1214, 1244, 1274,
  1284, 1294, 1296, 1304, 1307, 1318, 1420, 1426, 1434, 1442, 1465, 1499, 1500, 1513, 1516, 1526,
  1548, 1557, 1569, 1570, 1601, 1614, 1773, 1787, 1791, 1793, 1823, 1825, 1831, 1881, 1967, 2002,
  2012, 2014, 2015, 2024, 2043, 2055, 2089, 2114, 2146, 2160, 2175, 2178, 2213, 2489, 2491, 2570,
  2699, 2700, 2740, 2766, 2858, 2859, 2929, 2960, 3041, 3067, 3118, 3137, 3226, 3244, 3285, 3286,
  3304, 3308, 3338, 3345, 3373, 3409, 3410, 3426, 3458, 3485, 3486, 3498, 3532, 3533, 3535, 3551,
  3552, 3553, 3555, 3556, 3557, 3558, 3559, 3560, 3561, 3563, 3565, 3572, 3573, 3575, 3576, 3577,
  3582, 3583, 3584, 3585, 3587, 3598, 3618, 3624, 3684, 3719, 3726, 3765, 3818, 4129, 4136, 4253,
  4254, 4265, 4576, 4584, 4659, 4699, 900051, 900129, 900171, 900180, 900181, 900233, 900250,
  900257, 900299, 900301, 900339, 900344
]
```

### Protocolo obligatorio para nuevas preguntas

1. Partir del commit verificado de `v7-contenidos` que publique la base auditada y conservar el orden, la identidad de todos los registros y el conjunto de bajas definitivas.
2. Obtener **dos revisiones independientes, jurídicas y de calidad**, por cada pregunta nueva antes de incorporarla. Cada lectura comprueba con fuentes oficiales vigentes el enunciado, la clave, cada distractor y la explicación. Registrar por ID ambas lecturas, la referencia exacta y el resultado.
3. Resolver las discrepancias antes de publicar. Mantener fuera del banco activo los casos bloqueados y verificar integridad, compatibilidad del progreso y exclusión de las bajas en los modos de juego. Registrar el commit y verificar después los archivos efectivamente servidos.
4. Mantener la revisión de las preguntas ya aprobadas. Reabrir exclusivamente los IDs afectados por un error detectado o por un cambio normativo.


### Cierre de publicación — 2 de diciembre de 2026

- **Base oficial publicada:** rama `v7-contenidos`, commit [`20ba72c8227ff3da4c71b4e2a9150eade5006d34`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/20ba72c8227ff3da4c71b4e2a9150eade5006d34). Partir de esta base o de sus sucesores verificados para toda ampliación, nunca de ZIP históricos.
- Publicación autorizada expresamente por el responsable. Se trasladaron conjuntamente y exclusivamente los tres blobs del candidato `f2d0cbbb8d03216626dfa78dd1392f4ad043b400`: `auditorias/questions-v7-candidate.json`, `auditorias/defensor-v7-audit.json` y `hoy-estudiamos/programa.json`. Los demás archivos de producción permanecen intactos. Se comprobó el nuevo HEAD y se volvieron a leer los tres archivos de producción: 5.124 IDs únicos, 3.937 activas, 1.187 inactivas y `ue-reforma` con 24 de 24 elegibles. Las 167 bajas definitivas quedan aplicadas.
- Respaldo de producción anterior: rama `v7-respaldo-antes-auditoria-2026-12-02`, commit `065c06b8364d9f9c70d6e0789db9367ffc1d3c1f`. No restaurar directamente ese banco a clientes que ya aceptaron las bajas: conservar las inactivaciones definitivas y comprobar compatibilidad antes de cualquier reversión.
- Android 714 validado por el propietario sobre 713; laboratorio web de pruebas conserva 1.790 puntos al cambiar de banco, según el propietario. La prueba específica en Safari/iPhone real, los rankings conectados en el laboratorio web y la recepción del banco definitivo en dispositivos tras esta publicación siguen sin verificarse. No se modificaron APK, Netlify ni Firebase durante esta publicación.
