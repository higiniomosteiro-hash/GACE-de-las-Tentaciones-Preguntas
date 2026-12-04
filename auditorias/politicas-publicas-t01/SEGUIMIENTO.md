# Políticas Públicas · Unidad 3, Tema 1

Base de contenidos `20ba72c8227ff3da4c71b4e2a9150eade5006d34`, confirmada en `v7-contenidos` el 4 de diciembre de 2026. El [seguimiento de la auditoría](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/blob/6777b411f881c485b5978b4dafdf0320ad8d9b7f/auditorias/integral-calidad/SEGUIMIENTO.md) recoge las 167 bajas definitivas y la conservación del progreso.

## Punto de reanudación

| Lote | IDs | Estado | Revisiones |
| --- | --- | --- | --- |
| 1 | 900420–900459 | 40 altas aprobadas e incorporadas al candidato | [Dos lecturas y revalidación](lote-01-revision.json) |
| 2 | 900460–900499 | 40 redactadas y leídas. Ajustes y revalidación pendientes | Pendiente de incorporar |

El lote 1 cubre gobernanza TIC (19) y acceso electrónico (21). De sus 40 preguntas, 15 son de memoria y 25 de estilo INAP. Hay 7 básicas, 20 intermedias y 13 avanzadas. La lectura A pidió cambios en 5 y la B en 12. Ambas aprobaron las 17 preguntas con cambios, incluidos ajustes editoriales adicionales.

Destino del candidato `v7-politicas-publicas-t01`. El siguiente lote reúne modernización, Agenda Digital y calidad y atención. Reanudar desde el último commit de esa rama y consultar los registros por ID antes de incorporar el siguiente lote. Durante esta sesión los borradores y las lecturas en curso se conservan en `/tmp/gace-t01/`. La versión válida de cada lote se recupera directamente de los JSON y registros de revisión del commit.

## Integridad y compatibilidad del lote 1

Se añaden registros al final de `auditorias/defensor-v7-audit.json`. Android 714 exige que el banco principal siga conteniendo exactamente 4.705 preguntas y que el tramo complementario tenga IDs consecutivos desde 900001. Se conservan los 5.124 objetos previos con identidad, posición, respuesta y estado originales. Permanecen 1.187 registros inactivos, incluidas las 167 bajas definitivas. El candidato contiene 5.164 registros y 3.977 activos. Los 30 cupos del programa se mantienen.

El validador, el cálculo de claves de progreso, el descubrimiento de materias y el filtro del simulacro de [Android 714](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones/tree/07b1dcd55a34dbea534025cc0f9df74153f738df) se ejecutaron en JVM con los dos bancos. Se conservaron 20.496 claves previas, el validador rechazó una reactivación simulada, el selector excluyó las 167 bajas y el conjunto elegible pasó de 1.309 a 1.334 preguntas. En web se preserva el contrato JSON por ID. La comprobación de la web desplegada en Safari de iPhone con el candidato queda pendiente.

La comparación de duplicidades examinó las preguntas nuevas contra los 5.124 registros oficiales y contra los restantes JSON históricos del repositorio con enunciados, incluidas preguntas inactivas. Se examinaron coincidencias normalizadas, similitud de enunciado y conceptos del tema. Los candidatos más próximos al umbral alto preguntaban por el informe anual del Defensor del Pueblo, de objeto y órgano distintos. Quedaron cero duplicados de alta.

Para repetir la comprobación de integridad, ejecutar `python3 auditorias/politicas-publicas-t01/verificar.py`. El repositorio local debe contener el commit de auditoría indicado en el script. Se preserva el programa y sus listas explícitas.

## Criterio y fuentes

Se revisaron las 35 páginas del material de mayo de 2026. Se priorizaron las reglas y distinciones útiles para test A2 y se reservó la historia para los planes expresamente examinables. El programa de la convocatoria de noviembre de 2026 sitúa ahora la Administración electrónica y el acceso electrónico en IV.12. La ampliación conserva el alcance de la unidad del material solicitado e identifica esa diferencia de programa. [Convocatoria oficial, anexo VII](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839)

Los cuestionarios INAP 13/GACE–L y 14/GACE–L muestran el uso de alternativas que varían órgano, alcance y requisitos, y la presencia de contenidos como CAF y el acceso electrónico. Para la regulación se emplea el BOE vigente. [Cuestionario 2013](https://sede.inap.gob.es/documents/10136/1715707/ExamenGACE_L%25202013.pdf/d1c595aa-b696-432e-a3cd-54a76190b894) · [Cuestionario 2014](https://www.inap.es/documents/59312/1771592/Examen%2520GACE-L%25202014.pdf/bd51a2e0-142e-95a5-8e18-7d55ed2bcca4)

Fuentes del lote 1. [RD 1125/2024](https://www.boe.es/buscar/act.php?id=BOE-A-2024-22935) · [RD 1118/2024](https://www.boe.es/buscar/act.php?id=BOE-A-2024-22929) · [Constitución efectiva de la AEAD](https://digital.gob.es/comunicacion/notas-prensa/secretaria-estado-funcion-publica/2025/02/2025-02-21.html) · [RD 203/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-5032) · [Ley 39/2015](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565) · [Ley 40/2015](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10566)

La publicación de contenidos queda sujeta a autorización expresa.
