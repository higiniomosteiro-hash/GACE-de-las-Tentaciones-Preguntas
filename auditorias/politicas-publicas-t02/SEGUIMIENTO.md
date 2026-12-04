# Políticas Públicas · Unidad 3, Tema 2

Candidato acumulativo `v7-politicas-publicas-t02`. Base confirmada en GitHub en el commit [`1ed0ed645d75`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/1ed0ed645d7519bd77b595afd6362fe3e50dc4f4) de `v7-politicas-publicas-t01`. El [seguimiento del Tema 1](../politicas-publicas-t01/SEGUIMIENTO.md) recoge la metodología, las 80 preguntas base y las verificaciones de la auditoría anterior.

## Punto de reanudación

| Lote | IDs | Contenido | Estado |
| --- | --- | --- | --- |
| [1](lote-01-revision.json) | 900500–900535 | Política económica, presupuestaria y gasto público | 36 aprobadas e incorporadas |
| [2](lote-02-revision.json) | 900536–900571 | Política fiscal y unidad de mercado | 36 aprobadas e incorporadas |

Cada lote se guarda en GitHub con los dos dictámenes independientes por ID y, si se cambia la pregunta, su revalidación. El primer lote quedó guardado en [`bac5779cc0ab`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/bac5779cc0abc4648102a6820f5c9f03baf9fb19). El HEAD de la rama contiene los dos lotes. La versión validada se recupera directamente de los JSON y registros de revisión del commit.

Se eligieron 72 preguntas en dos lotes de 36 tras examinar las 27 páginas del temario. Los cinco apartados siguen el orden del CEF, que coincide con el tema 2 del bloque III de la convocatoria vigente. La estabilidad presupuestaria interna ya tiene cobertura amplia en Gestión Financiera. Se priorizaron las distinciones nuevas y los supuestos útiles, sin descartar reglas examinables de menor frecuencia como la composición del Comité Técnico de Cuentas Nacionales. [Programa oficial, anexo VII](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839)

## Distribución y revisión

| Apartado CEF | Total | Memoria | INAP | Básica | Intermedia | Avanzada |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Política económica actual | 15 | 5 | 10 | 2 | 8 | 5 |
| Política presupuestaria | 14 | 5 | 9 | 2 | 7 | 5 |
| Evolución y distribución del gasto público | 7 | 2 | 5 | 1 | 5 | 1 |
| Política fiscal | 9 | 2 | 7 | 1 | 5 | 3 |
| Unidad de mercado | 27 | 7 | 20 | 2 | 15 | 10 |
| **Total** | **72** | **21** | **51** | **8** | **40** | **24** |

| Lote | Aprobadas inicialmente por A | Aprobadas inicialmente por B | Cambios revalidados por ambas | Aprobadas definitivamente por ambas |
| --- | ---: | ---: | ---: | ---: |
| 1 | 31 de 36 | 33 de 36 | 12 | 36 de 36 |
| 2 | 28 de 36 | 29 de 36 | 9 | 36 de 36 |

Los dos revisores comprobaron individualmente el enunciado, la clave, las alternativas, la explicación y la referencia. Cada posición correcta aparece nueve veces por lote y dieciocho en el conjunto. Se emplearon supuestos para distinguir reglas de distintos marcos y ejercitar la interpretación, con 51 preguntas de estilo INAP.

Se evitaron preguntas aisladas de cifras coyunturales o antiguas y los conceptos de estabilidad interna ya examinados en el banco. Los datos fechados ilustran cómo distinguir ejecución, previsiones, cuotas y cifras nominales. Se incluyó la evolución observada en el informe COFOG 2020–2024 con la advertencia de provisionalidad del dato de 2024. Las preguntas de la Ley 20/2013 distinguen el régimen anulado por el Tribunal Constitucional, el vigente y la reforma de noviembre de 2026.

El cribado abarcó los 5.204 registros previos, incluidas las 80 preguntas del Tema 1 y las inactivas, además de los JSON históricos del repositorio. Se examinaron 11.926 registros con enunciado, con 7.637 enunciados históricos normalizados distintos. Se compararon las altas entre sí y con esos enunciados por coincidencia normalizada, similitud de palabras y de caracteres y consulta dirigida por conceptos. Se sustituyó una pregunta que se solapaba con el ID 2056 por otra que distingue el tratamiento de la cofinanciación nacional en los dos marcos fiscales. Las restantes coincidencias próximas corresponden a hechos distintos. Cero altas duplicadas detectadas.

## Fuentes

- Marco europeo y política económica. [Reglamento (UE) 2024/1263](https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-80630) · [Plan Fiscal y Estructural de España 2025–2028](https://portal.mineco.gob.es/es-es/ministerio/estrategias/Paginas/Plan-Fiscal-y-Estructural-de-medio-plazo_2025-2028.aspx) · [Informe de Progreso Anual de España 2026](https://portal.mineco.gob.es/MediaArticulo/Informe-Situacion-2026.pdf#page=3) · [INE, Contabilidad Nacional Trimestral](https://www.ine.es/dyngs/Prensa/es/avCNTR3T26.htm)
- Recuperación. [NextGenerationEU y MRR](https://planderecuperacion.gob.es/preguntas/que-es-el-fondo-de-recuperacion-nextgenerationeu) · [Reglamento (UE) 2021/241 consolidado](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02021R0241-20240301)
- Presupuesto y gasto. [Ley Orgánica 2/2012](https://www.boe.es/buscar/act.php?id=BOE-A-2012-5730) · [Ley Orgánica 6/2013](https://www.boe.es/buscar/act.php?id=BOE-A-2013-11935) · [SEC 2010](https://www.boe.es/buscar/doc.php?id=DOUE-L-2013-81250) · [IGAE, informe COFOG 2020–2024](https://www.igae.pap.hacienda.gob.es/sitios/igae/es-ES/Contabilidad/ContabilidadNacional/Publicaciones/Documents/AAPP_A/Funcional%202020-2024.pdf#page=6)
- Política fiscal. [Ley General Tributaria](https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186) · [Ley General Presupuestaria](https://www.boe.es/buscar/act.php?id=BOE-A-2003-21614) · [Banco de España, estabilización fiscal](https://www.bde.es/f/webbde/SES/Secciones/Publicaciones/PublicacionesAnuales/InformesAnuales/16/Fich/inf2016.pdf#page=126) · [AIReF, Spending Review](https://www.airef.es/es/spending-review/)
- Unidad de mercado. [Constitución, art. 139](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a139) · [Ley 20/2013, texto consolidado](https://www.boe.es/buscar/act.php?id=BOE-A-2013-12888) · [STC 79/2017](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2017-8464) · [Ley 17/2009](https://www.boe.es/buscar/act.php?id=BOE-A-2009-18118) · [Ley 18/2022, art. 6](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2022-15818) · [Real Decreto-ley 43/2026, art. 5](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24701)
- Se reutilizaron los cuestionarios de 2023 y 2024 consultados durante el Tema 1. El ejercicio de 2023 incluye una pregunta datada sobre el Programa de Estabilidad con datos de déficit. El banco practica cómo se interpretan los datos y cómo se aplica el marco vigente, con las fechas de referencia explícitas. [INAP, primer ejercicio de 2023](https://www.inap.es/documents/59312/2194895/Cuestionario%2BGACE-L.pdf/fe7fcc8a-3084-c0f5-f1b5-68a191dac244#page=3)

## Integridad

Los 4.705 registros del archivo principal y el programa se conservan byte por byte. Los 499 registros del complemento previo, incluidas las 80 preguntas del Tema 1, se conservan íntegros, en su orden y con sus claves. Las altas se añaden desde 900500 al final de `auditorias/defensor-v7-audit.json`. El candidato suma 5.276 registros, de los que 4.089 están activos y 1.187 inactivos. Se conservan las 167 bajas definitivas.

Para repetir la comprobación acumulativa, ejecutar `python3 auditorias/politicas-publicas-t02/verificar.py`. Se contrasta el estado con el commit preexistente y se verifica cada alta frente a sus dictámenes. Se comprobó en JVM el validador de Android 714, las 20.816 claves de progreso previas, el descubrimiento de ambos temas bajo la misma categoría y la exclusión de las 167 bajas del simulacro. El conjunto elegible pasa de 1.360 a 1.411. La lectura JavaScript conserva la identidad por ID. La APK de prueba entregada anteriormente sigue fijada a un commit previo. Continúa pendiente una prueba en Safari de iPhone con el cliente real. La rama de producción queda a la espera de autorización.
