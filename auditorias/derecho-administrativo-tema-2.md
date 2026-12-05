# Derecho Administrativo · Tema 2

**Rama candidata** `candidata/derecho-administrativo-tema-2` · **commit de contenidos** `515f0646e5f85d607764e4c66a04824619215cd7`  
**Base oficial verificada** `v7-contenidos` en `3f7237ef0b7310176baf8a5b41bd895aeabc20b7` · **estado** pendiente de revisión y autorización de publicación.

## Banco y calendario

| Bloque | IDs nuevos | Memorización | Tipo INAP | Ficha y Examen del día |
| --- | --- | ---: | ---: | --- |
| Concepto, clases y límites | 900572–900589 | 6 | 12 | 15 dic. de 2026 · 20 preguntas |
| Elaboración y vigencia | 900590–900613 | 11 | 13 | 16 dic. · 24 preguntas |
| Control de reglamentos ilegales | 900614–900639 | 12 | 14 | 17 dic. · 28 preguntas |
| Costumbre, precedente y principios generales | 900640–900648 | 3 | 6 | 18 dic. · 16 preguntas |
| Tratados internacionales | 900649–900661 | 5 | 8 | 19 dic. · 20 preguntas |
| **Total** | **90 altas** | **37** | **53** | **5 fichas y 5 exámenes** |

El banco pasa de **5.276** a **5.366** registros, con **4.179 activas** y **1.187 inactivas**. Se añadieron las preguntas al final del complemento que consume V715. Los 5.276 objetos previos, sus posiciones y las 30 fichas anteriores se conservaron. Los exámenes usan 109 candidatos por ID, incluidas 19 preguntas activas ya existentes. Cada ficha supera 1.100 palabras y tiene un único Examen del día en el manifiesto.

Se priorizaron los criterios que resuelven un test o supuesto. Se descartaron teorías históricas de la potestad reglamentaria, atribuciones doctrinales, clasificaciones marginales y legislación derogada. La comparación con el banco evitó repetir el artículo 47.2, la irretroactividad del artículo 9.3 CE, trámites ya cubiertos del artículo 26 de la Ley del Gobierno y el control previo de tratados. Se contrastaron costumbre, tratados y plazo de audiencia con las preguntas 55 y 58 del primer ejercicio GACE de acceso libre de 2011. El contraste con exámenes quedó limitado a esa muestra verificable. [Cuestionario oficial del INAP](https://www.inap.es/documents/10136/1690899/examen%2520gaceli2011.pdf/20ad35a4-2ca0-ea54-5311-6de0af00f87d#page=7)

## Criterios jurídicos aplicados

- **Límites y trámites.** Se examina el efecto jurídico de cada límite, aunque los materiales agrupen de manera distinta la jerarquía y la irretroactividad. Se aplicó la redacción del artículo 26.2 vigente desde el 3 de abril de 2025 y se distinguieron la consulta previa, la audiencia ordinaria y la urgencia. [Ley del Gobierno](https://www.boe.es/buscar/act.php?id=BOE-A-1997-25336#a26)
- **Alcance de la STC 55/2018.** Se distinguieron la iniciativa legislativa autonómica, las bases estatales aplicables a sus reglamentos, los dos incisos anulados del artículo 129.4 y las previsiones del artículo 133 que preservó el fallo. [STC 55/2018, FJ 7 y fallo](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-8574)
- **Control y efectos.** Se verificaron el objeto y plazo de cada recurso, las excepciones de la cuestión de ilegalidad, el alcance de las sentencias y los efectos sobre actos firmes. Se distinguieron el dictamen preceptivo y el favorable exigido para la revisión de oficio. Las competencias se expresaron con la denominación judicial vigente. [Ley 29/1998](https://www.boe.es/buscar/act.php?id=BOE-A-1998-16718) · [Ley 39/2015](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565#a106) · [Ley Orgánica 1/2025](https://www.boe.es/buscar/act.php?id=BOE-A-2025-76)
- **Tratados.** Se distinguieron incorporación, aplicación directa y prevalencia frente al Derecho interno. La prevalencia respeta las normas de rango constitucional y puede desplazar la ley interna en el litigio concreto. [Ley 25/2014](https://www.boe.es/buscar/act.php?id=BOE-A-2014-12326#a31) · [STC 140/2018, FJ 6](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-957)

## Validaciones e incidencias heredadas

Se revisaron las 90 claves y referencias jurídicas. El cotejo de duplicados exactos y por similitud abarcó los 5.276 registros previos, con revisión de los pares próximos. El barrido editorial de las altas, fichas, metadatos y preguntas reutilizadas dio cero coincidencias. Pasaron los controles de IDs, actividad, estructura y cupos de las 35 fichas, dos casos JVM con el cargador Android y seis casos Node con las pruebas de contenidos de la PWA. Las pruebas usaron lecturas locales, con sockets IP bloqueados. La comprobación de clientes se hizo en JVM y Node.

El script histórico `scripts/validar_banco.py` consulta dos JSON anteriores a V715. Emitió 345 avisos o errores en la base y 440 en la candidata, incluidos falsos avisos de IDs ausentes de los cinco exámenes nuevos. Ambos cargadores V715 validaron esos IDs y sus cupos con los archivos remotos vigentes. También se detectaron referencias editoriales heredadas en preguntas de elaboración normativa, por ejemplo 2680 y 2708. Esas preguntas se excluyeron de los exámenes nuevos y no se editaron.
