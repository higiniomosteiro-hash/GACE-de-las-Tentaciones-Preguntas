# Políticas Públicas · Unidad 3, Tema 2

Candidato acumulativo `v7-politicas-publicas-t02`. Base confirmada en GitHub en el commit [`1ed0ed645d75`](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/1ed0ed645d7519bd77b595afd6362fe3e50dc4f4) de `v7-politicas-publicas-t01`. El [seguimiento del Tema 1](../politicas-publicas-t01/SEGUIMIENTO.md) recoge la metodología, las 80 preguntas base y las verificaciones de la auditoría anterior.

## Punto de reanudación

| Lote | IDs | Contenido | Estado |
| --- | --- | --- | --- |
| [1](lote-01-revision.json) | 900500–900535 | Política económica, presupuestaria y gasto público | 36 aprobadas e incorporadas |
| 2 | 900536–900571 | Política fiscal y unidad de mercado | Redactado. Revisión en curso |

Cada lote se guarda en GitHub con los dos dictámenes independientes por ID y, si se cambia la pregunta, su revalidación. Durante la sesión, el borrador y los dictámenes pendientes del segundo lote se conservan en `/workspace/scratch/gace-politicas-t02/` y `/tmp/gace-t02/`. La última versión validada se recupera directamente de la rama y de los registros de revisión.

Se eligieron 72 preguntas en dos lotes de 36 tras examinar las 27 páginas del temario. Los cinco apartados siguen el orden del CEF, que coincide con el tema 2 del bloque III de la convocatoria vigente. La estabilidad presupuestaria interna ya tiene cobertura amplia en Gestión Financiera. Se priorizaron las distinciones nuevas y los supuestos útiles, sin descartar reglas examinables de menor frecuencia como la composición del Comité Técnico de Cuentas Nacionales. [Programa oficial, anexo VII](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839)

## Lote 1

La primera lectura aprobó 31 de 36 y la segunda, 33 de 36. Las dos aprobaron todas las versiones definitivas. Se corrigieron distractores y referencias, la salvedad de REPowerEU y el registro en cuenta de control cuando opera una cláusula de salvaguardia. El cribado detectó un solapamiento con el ID 2056. La nueva pregunta distingue la cofinanciación nacional en el marco europeo y los fondos finalistas en la regla española.

El lote contiene 15 de política económica, 14 de política presupuestaria y 7 de gasto público. Hay 12 de memoria y 24 de estilo INAP. Cada posición correcta aparece nueve veces. Se incluye un resultado datado del informe COFOG 2020–2024 y se distingue la ejecución de las previsiones en el Informe de Progreso Anual de 2026.

## Fuentes del lote 1

- Marco europeo y política económica. [Reglamento (UE) 2024/1263](https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-80630) · [Plan Fiscal y Estructural de España 2025–2028](https://portal.mineco.gob.es/es-es/ministerio/estrategias/Paginas/Plan-Fiscal-y-Estructural-de-medio-plazo_2025-2028.aspx) · [Informe de Progreso Anual de España 2026](https://portal.mineco.gob.es/MediaArticulo/Informe-Situacion-2026.pdf#page=3) · [INE, Contabilidad Nacional Trimestral](https://www.ine.es/dyngs/Prensa/es/avCNTR3T26.htm)
- Recuperación. [NextGenerationEU y MRR](https://planderecuperacion.gob.es/preguntas/que-es-el-fondo-de-recuperacion-nextgenerationeu) · [Reglamento (UE) 2021/241 consolidado](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02021R0241-20240301)
- Presupuesto y gasto. [Ley Orgánica 2/2012](https://www.boe.es/buscar/act.php?id=BOE-A-2012-5730) · [Ley Orgánica 6/2013](https://www.boe.es/buscar/act.php?id=BOE-A-2013-11935) · [SEC 2010](https://www.boe.es/buscar/doc.php?id=DOUE-L-2013-81250) · [IGAE, informe COFOG 2020–2024](https://www.igae.pap.hacienda.gob.es/sitios/igae/es-ES/Contabilidad/ContabilidadNacional/Publicaciones/Documents/AAPP_A/Funcional%202020-2024.pdf#page=6)
- Se reutilizaron los cuestionarios de 2023 y 2024 consultados durante el Tema 1. El ejercicio de 2023 incluye una pregunta datada sobre el Programa de Estabilidad con datos de déficit. El banco practica cómo se interpretan los datos y cómo se aplica el marco vigente, con las fechas de referencia explícitas. [INAP, primer ejercicio de 2023](https://www.inap.es/documents/59312/2194895/Cuestionario%2BGACE-L.pdf/fe7fcc8a-3084-c0f5-f1b5-68a191dac244#page=3)

## Integridad

Los 4.705 registros del archivo principal y el programa se conservan byte por byte. Los 499 registros del complemento previo, incluidas las 80 preguntas del Tema 1, se conservan íntegros, en su orden y con sus claves. Las altas se añaden desde 900500 al final de `auditorias/defensor-v7-audit.json`. Permanecen 1.187 registros inactivos, incluidas las 167 bajas definitivas.

Para repetir la comprobación acumulativa, ejecutar `python3 auditorias/politicas-publicas-t02/verificar.py`. Se contrasta el estado con el commit preexistente y se verifica cada alta frente a sus dictámenes. Se comprobó el contrato Android 714 en JVM con el validador, claves de progreso, descubrimiento de los temas y selector de simulacro. La APK de prueba entregada anteriormente sigue fijada a un commit previo. Continúa pendiente una prueba en Safari de iPhone con el cliente real. La rama de producción queda a la espera de autorización.
