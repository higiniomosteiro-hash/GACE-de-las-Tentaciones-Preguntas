# Poder legislativo · Informe de la candidata V715

**Resultado al 15 de diciembre de 2026.** Se proponen 140 preguntas activas, siete fichas y siete exámenes. La candidata queda pendiente de revisión independiente. No se ha actualizado la rama oficial.

- Rama independiente `candidata/oe-t5-poder-legislativo`.
- Base de `v7-contenidos` comprobada en el remoto antes de comenzar y al cerrar los contenidos, `77411963554dbb3eacc787c2ed17e0aaecff96b9`. Se revisaron las integraciones recientes de Reglamento y la corrección de la numeración de La ley y MAIN. La copia de trabajo inicial estaba en `399c5f8`.
- [Commit de contenidos](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/4645dce07afcfb920630ab9825b9a503641df800) `4645dce07afcfb920630ab9825b9a503641df800`. Incluye los datos, el calendario y las fichas. El commit posterior solo incorpora este informe y los dos anexos.
- [Clasificación múltiple](oe5-clasificacion-multiple.md) agrupa 145 candidatas activas y documenta aparte 29 inactivas. [Susceptible de examen](oe5-susceptible-de-examen.md) justifica 47 selecciones nuevas con sus respectivos enlaces oficiales. No se han añadido campos ni filtros.

## Altas y programación

Cada fila incluye ocho preguntas de memoria y doce de estilo INAP. Cada enlace abre la ficha del día. El examen se limita a los veinte IDs del intervalo indicado, sin mezclar otros subtemas. Las fechas son de diciembre de 2026, zona Europe/Madrid.

| Día | Subtema y ficha | IDs | Nivel 1 | Nivel 2 | Nivel 3 | Palabras |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 20 | [Elección y composición](../hoy-estudiamos/oe5-elecciones.md) | 900712–900731 | 4 | 11 | 5 | 1.242 |
| 21 | [Estatuto y prerrogativas](../hoy-estudiamos/oe5-estatuto.md) | 900732–900751 | 3 | 13 | 4 | 1.205 |
| 22 | [Constitución de las Cámaras, Mesas y autonomía](../hoy-estudiamos/oe5-mesas.md) | 900752–900771 | 4 | 10 | 6 | 1.203 |
| 23 | [Grupos, sesiones y Diputación Permanente](../hoy-estudiamos/oe5-grupos.md) | 900772–900791 | 5 | 9 | 6 | 1.197 |
| 24 | [Acuerdos, control y funciones](../hoy-estudiamos/oe5-control.md) | 900792–900811 | 3 | 12 | 5 | 1.215 |
| 25 | [Iniciativa legislativa](../hoy-estudiamos/oe5-iniciativa.md) | 900812–900831 | 4 | 11 | 5 | 1.231 |
| 26 | [Procedimiento legislativo y Senado](../hoy-estudiamos/oe5-procedimiento.md) | 900832–900851 | 3 | 8 | 9 | 1.252 |
| **Total** | **7 exámenes de 20** | **140 altas** | **26** | **74** | **40** | **8.545** |

El recuento de palabras usa la separación por espacios en blanco del validador del repositorio. La dificultad es una estimación editorial. El nivel 1 corresponde a recuerdo directo, el 2 a distinciones o aplicaciones simples y el 3 a cómputos, condiciones acumuladas o excepciones.

| Formato | A | B | C | D | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Memoria | 14 | 14 | 14 | 14 | 56 |
| Tipo INAP | 21 | 21 | 21 | 21 | 84 |
| **Total** | **35** | **35** | **35** | **35** | **140** |

Cada día hay cinco claves por posición. Se comprobaron cuatro alternativas distintas tras normalización y una sola coincidencia con la clave en cada registro. Se revisó la longitud de las alternativas. En 29 preguntas la correcta es estrictamente la más larga. La valoración de los distractores es editorial y queda abierta a la revisión independiente.

## Integridad del banco y calendario

| V715 | Antes | Después |
| --- | ---: | ---: |
| Principal | 4.705 | 4.705 |
| Complemento | 711 | 851 |
| Registros | 5.416 | 5.556 |
| Activos | 4.229 | 4.369 |
| Inactivos | 1.187 | 1.187 |
| Fichas en published | 35 | 42 |
| Sesiones en order | 34 | 41 |

Se compararon los dos bancos de V715 con la base. El fichero principal `auditorias/questions-v7-candidate.json` y el histórico `questions.json` son idénticos byte a byte a sus originales. En `auditorias/defensor-v7-audit.json` se conservó el prefijo completo hasta el cierre del último objeto y se añadieron los nuevos tras 900711. Los 5.416 objetos históricos coinciden íntegramente y en el mismo orden, incluidas las opciones, posiciones correctas e inactividad.

En [programa.json](../hoy-estudiamos/programa.json) solo cambió la fecha de actualización y se añadieron elementos al final de las dos listas. Se compararon todos los registros anteriores, incluido el material de biblioteca `main-elaboracion`, que no forma parte del orden diario. Se comprobó que las 42 fichas tienen archivo y suficientes candidatas activas, y que no se repiten fechas diarias. Las siete nuevas usan `excludeInactive` y 140 IDs activos diferentes, cada uno en un solo examen. No se modificaron aplicaciones, despliegues ni servicios.

## Control de duplicidades

Se optó por 140 preguntas frente al máximo orientativo de 250. Los temas previos ya cubren buena parte de la Constitución, las leyes, los tratados y la tramitación presupuestaria. Se evitaron variantes inversas o de mera redacción, en especial sobre los plazos del Senado, la sanción, la convalidación y las mayorías básicas de investidura y censura.

- Se compararon las altas con los 5.416 registros anteriores, incluidos los inactivos, y entre sí. Cero coincidencias literales de enunciado al normalizar mayúsculas, tildes, espacios y puntuación.
- Se calcularon similitudes de enunciado y respuesta mediante TF-IDF de palabras y pares de palabras, combinado con fragmentos de tres a cinco caracteres. Se cubrieron 758.240 pares con el fondo previo y 9.730 internos. Se revisaron las cercanías junto con búsquedas por institución, precepto y hecho determinante de la respuesta. No se identificaron duplicados conceptuales sin resolver. La similitud por sí sola no acredita equivalencia semántica.
- La selección se limitó a Derecho positivo y jurisprudencia. En el cotejo aparecieron referencias a clasificaciones académicas o tipologías en 718–723, 738, 739, 2884 y 2950. El ID 2933 es un caso histórico comparado de posible interés para esa revisión. Se dejan anotados sin modificarlos ni realizar una búsqueda retrospectiva de doctrina.

| Registros cercanos | Diferencia que justifica mantener la pregunta nueva |
| --- | --- |
| 75 y 900719 | Escaños asignados frente al máximo de candidatos que puede votar una persona. |
| 2203, 2205, 2952 y 900729 | Isla y vigencia de la reforma frente a eficacia electoral diferida. |
| 86 y 900744 | Identificación de la inviolabilidad frente a su subsistencia tras el cese. |
| 2028 y 900768 | Exclusión de la ley presupuestaria frente a coordinación que se conserva. |
| 900780 y 900781 | Aplicación temporal del porcentaje nacional frente a base territorial de la media. |
| 118, 900819 y 900841 | Mínimo de firmas, plazo para inclusión de iniciativa popular y efecto del silencio en una proposición de diputados. |
| 2108 y 900835 | Documento elaborado por la ponencia frente al órgano que la designa. |
| 784, 2117 y 900848 | Veto ordinario frente a la mayoría que subsiste para una ley orgánica. |
| 789, 900847 y 900849 | Mayoría constitucional, devolución para segundo dictamen y recuperación del texto inicial después del Senado. |

## Contraste jurídico

Cada alta contiene explicación, referencia al artículo o fundamento y enlace al BOE. Se cotejaron las claves con los textos oficiales, se comprobaron los destinos de los enlaces dentro de los consolidados y se revisaron las reglas temporales. El desglose indica la fuente principal de cada alta.

| Fuente | Altas | Materias contrastadas |
| --- | ---: | --- |
| [Constitución Española](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229) | 37 | Arts. 67 a 79, iniciativa, prioridad, veto y control |
| [LO 5/1985](https://www.boe.es/buscar/act.php?id=BOE-A-1985-11672) | 20 | Arts. 42, 96, 119, 155 a 166 y DA séptima |
| [Reglamento del Congreso](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196) | 51 | Constitución, estatuto, grupos, órganos, plazos, trámite legislativo y confianza |
| [Reglamento del Senado](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830) | 19 | Constitución, suplicatorio, grupos, iniciativas y correcciones |
| [LO 3/1984](https://www.boe.es/buscar/act.php?id=BOE-A-1984-7249) | 10 | Admisibilidad, amparo, firmas y tramitación de la iniciativa popular |
| [Ley 47/2003](https://www.boe.es/buscar/act.php?id=BOE-A-2003-21614#a2) | 1 | Art. 2.3 y autonomía presupuestaria |
| [LO 2/1982](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11584#atreinta) | 1 | Art. 30.Uno, consejeros por Cámara y mayoría |
| [STC 63/2025](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7429) | 1 | FFJJ 10 y 11 y fallo sobre la urgencia de proposiciones |

**Puntos sensibles para la revisión**

- La [reforma del artículo 69.3](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-10881) difiere la eficacia de las circunscripciones de Ibiza y Formentera hasta la convocatoria prevista en la disposición transitoria. Se evitó fijar una composición total del Senado como cifra permanente.
- La [reforma del artículo 23 del Congreso](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-16353) entra en vigor en la XVI Legislatura. La ficha y los supuestos distinguen ambos regímenes.
- La recopilación adjunta atribuye al presidente del Senado la publicación del artículo 108.2. Se aplicó la [versión consolidada](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a108), que atribuye la calificación y la orden de publicación a la Mesa. También se distinguió la apertura de la Junta Preparatoria de la posterior Mesa de edad.
- El simulacro del CEF contiene portada y dos páginas de preguntas de desarrollo, sin plantilla ni opciones de test. Se utilizó para graduar supuestos y distinguir competencias, sin copiar enunciados ni extrapolar distractores inexistentes. Su apartado 4.a tiene conexión temática con 900768. No se documenta recurrencia en exámenes oficiales del INAP.

## Validación y límites

Las comprobaciones específicas de los archivos V715 pasaron. El validador histórico `scripts/validar_banco.py` consulta `questions.json`, el complemento de 33 registros de `data` y la antigua curación. Se ejecutó sobre la base y sobre la candidata. Emitió 440 incidencias en la primera y 587 en la segunda. La diferencia son 140 IDs que ese complemento no contiene y siete cupos que dependen de ellos. El cotejo directo contra V715 resolvió los siete cupos con veinte preguntas disponibles en cada uno. No se cambió el validador.

La verificación cubre datos, documentos y manifiesto. No se ejecutaron los clientes móviles ni se probaron despliegues. La revisión jurídica y de solapamiento se limita a esta ampliación. La etiqueta de estilo INAP no acredita procedencia oficial ni frecuencia estadística.
