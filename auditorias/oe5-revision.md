# Revisión del Tema 5 · Poder legislativo

**Candidata para revisión independiente · 16 de diciembre de 2026.** De las 150 preguntas originales se conservan activas 117 y se desactivan 33. Se añaden 50 preguntas originales, con lo que quedan **167 activas** de este tema. El cambio neto es de 17. Ningún ID desaparece.

**Límite de evidencia.** No fue posible acceder a los originales del INAP desde Cloud. Se consultaron el programa oficial, normas consolidadas y transcripciones públicas de ejercicios y claves. La verificación directa de cuestionarios y plantillas definitivas sigue pendiente. La selección de bajas es reversible y no presupone que una materia nunca haya sido examinada.

| Documento | Contenido |
| --- | --- |
| [Clasificación individual](oe5-revision-150.md) | 150 decisiones, fundamento normativo y motivo de cada baja |
| [Contraste GACE](oe5-contraste-gace.md) | Fuentes y límites, ejercicios, números de pregunta, claves, artículos y correspondencias con el banco |
| [Susceptible de examen](oe5-susceptible-de-examen.md) | Prioridades y distinción entre indicio, norma, reforma y material de academia |
| [Clasificación múltiple previa](oe5-clasificacion-multiple.md) | Reutilización de IDs de otras materias. Se conserva sin modificar |

## Integración y alcance

- Rama de partida `v7-contenidos`, commit [6d4b597](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/6d4b597ce0fab3354be790601024459175f995e7).
- [Rama candidata independiente](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/tree/candidata/oe5-revision-gace) · `candidata/oe5-revision-gace`. Commit de banco, fichas y calendario [f7b44aa](https://github.com/higiniomosteiro-hash/GACE-de-las-Tentaciones-Preguntas/commit/f7b44aa486049a318c62ccc2e98f7e837877a859). El commit siguiente incorpora este informe y sus anexos.
- El último identificador de partida era 900861. Se añadieron 900862–900911 al final de [defensor-v7-audit.json](defensor-v7-audit.json), con el contrato de datos de V715. Se conservaron los 5.566 registros anteriores en sus posiciones. Solo se modificó el booleano de inactividad en las 33 bajas.
- Sin cambios en los bancos principales, las aplicaciones, la infraestructura ni la rama oficial. No hubo auditoría de fondo de otros temas. El informe de la ampliación anterior permanece como antecedente histórico.

| Universo | Registros antes | Activos antes | Inactivos antes | Registros después | Activos después | Inactivos después |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Banco combinado V715 | 5.566 | 4.379 | 1.187 | 5.616 | 4.396 | 1.220 |
| Archivo de ampliaciones | 861 | 849 | 12 | 911 | 866 | 45 |
| Tema 5 por etiqueta propia | 150 | 150 | 0 | 200 | 167 | 33 |

Los totales combinan una sola vez los 4.705 registros de `questions-v7-candidate.json` y el archivo de ampliaciones. El recuento por tema no suma los IDs de otros temas usados en exámenes.

## Criterio y distribución

Las categorías A, B y C se aplican exclusivamente a la cohorte original. La XVI se desglosa para separar la actualización de los siete bloques iniciales. Los totales finales por subtema se calculan con la etiqueta efectiva de cada una de esas diez preguntas.

| Cohorte | A | B | C | Altas del subtema | Activas finales por etiqueta |
| --- | ---: | ---: | ---: | ---: | ---: |
| Elección y composición | 8 | 5 | 7 | 5 | 23 |
| Estatuto | 8 | 5 | 7 | 2 | 15 |
| Mesas y autonomía | 13 | 2 | 5 | 9 | 24 |
| Grupos y sesiones | 13 | 5 | 2 | 8 | 26 |
| Acuerdos, control y funciones | 12 | 5 | 3 | 18 | 40 |
| Iniciativa | 14 | 2 | 4 | 3 | 19 |
| Procedimiento legislativo | 9 | 6 | 5 | 5 | 20 |
| Actualización XVI, incluida en las etiquetas anteriores | 0 | 10 | 0 | — | — |
| **Total** | **77** | **40** | **33** | **50** | **167** |

Entre los nueve casos solicitados se desactivan **900723, 900724, 900728, 900737, 900747, 900760, 900766 y 900829**. Se mantiene **900850** como complemento del régimen de urgencia. Se elimina del repaso prioritario el detalle jurisprudencial. El interés directo está en el plazo del art. 90.3 CE. Se excluyeron autores, escuelas doctrinales y tipologías sin fundamento normativo.

## Cobertura de las lecturas

T corresponde a *Tema 5 Poder Legislativo CEF*, 14 páginas. L corresponde a *Tema 5 Legislación CEF*, 19 páginas. Las páginas agrupan los epígrafes relacionados. La tabla identifica ejemplos de cobertura, incluidos cruces preexistentes. Se ha priorizado el contenido sustantivo sobre memorizar la localización de cada precepto.

| Páginas | Apartado y resultado |
| --- | --- |
| T1–2, L1–2 | Representación, potestades e inviolabilidad institucional en 88, 1935, 2882 y 900867. Intervención de las Cortes sobre la Corona en 900042, 900043, 900050, 900053, 900059, 900062, 900076 y 900799. Defensor en 51, 900003 y 900894 |
| T2–4, L2–3 y 12 | Mandato, circunscripciones y distribución territorial en 67, 69, 72, 74–83 y 900712–900715. Se conservan 900720–900721 por el art. 162 LOREG. Paridad, orden de suplentes, ciudades y sufragio exterior en 900862–900865 |
| T4–5, L2–3 | Actas, inelegibilidad e incompatibilidad, inmunidad, inviolabilidad y aforamiento en 68, 70, 84, 86, 900732–900734, 900740, 900742–900746 y 900866–900867 |
| T3–6, L4 y 12–16 | Presidencia provisional y Secretarías en 900752–900754 y 900900. Mesa, simultaneidad, número de nombres, desempates y vacantes en 900756–900757, 900763–900765 y 900868–900875. El art. 38 RC regula vacantes de la Mesa del Congreso. Se evita extenderlo por analogía al Senado |
| T6–8, L4–5, 13 y 17 | Comisiones y Diputación Permanente en 98, 900777–900778, 900789–900791, 900880–900881. Investigación en 900883, 900805, 900795 y **102** para las conclusiones ante los tribunales |
| T7, L13 y 17 | Grupos del Congreso en 900772, 900774 y 900780–900781. Senado en 900773, 900775, 900787 y 900876–900879. El cómputo especial de 900785 se estudia después de la regla ordinaria |
| T8–9, L4–5, 9–10, 14 y 17 | Reuniones y acuerdos en 92, 94, 106, 108, 900800–900801. Voto a distancia en 900803 y 900882. Modalidades pedidas en 900804 y 900884–900887, con apoyo reglamentario complementario |
| T8–10, L9–10 | Investidura, preguntas e interpelaciones, confianza, censura, disolución y estados excepcionales en 117, 119, 121, 123, 131, 136, 138, 866–869, 900792–900793, 900796, 900807–900808, 900888, 900899 y 900908 |
| T9–10, L11–12 y 18 | Presupuestos, reserva legal económica, control y designaciones en 3, 5, 2004, 2028, 2031, 2100, 900798, 900889–900892 y 900895–900898. La presencia equilibrada se comprueba por Cámara |
| T9–11, L5–8 y 18 | Reserva orgánica, delegación, decreto ley y referéndum en 110, 116, 120, 763–767, 769, 788, 900904–900905. Tratados en 122, 712, 3132, 900650–900653 y 900660. Para la remisión de proyectos se reutiliza 2713 |
| T11–14, L6–7 y 15–19 | Vías de iniciativa en 118, 858, 900812–900816, 900819–900826, 900828 y 900901–900903. Admisión, destinatario, firmas, defensa, plazos y toma en consideración |
| T12–14, L5–7 y 15–16 | Enmiendas, ponencia, veto, urgencia y sanción en 107, 109, 111, 113, 784, 2102–2103, 900832–900838, 900840–900844 y 900906–900907 |

**Ajustes por vigencia.** Se mantiene la separación de Ibiza y Formentera de la [reforma constitucional](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-10881) y la [LO 2/2026](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-14329). El [art. 23 RC](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art23) cambia desde la XVI. La vía alternativa exige cinco diputados y una media territorial mínima del 10 % de votos válidos en las circunscripciones con representación o el 3 % nacional de votos válidos. El [art. 108.2 RS](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a108) vigente atribuye la calificación a la Mesa. Prevalece sobre la redacción anterior recogida en los materiales.

## Senado de la XVI Legislatura

**900852–900861 permanecen activos e idénticos.** El [RD 806/2026, art. 3](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20742) permite verificar la elección directa del 29 de noviembre de 2026. El total de 209 procede de 47 × 4 en las provincias peninsulares, 3 × 3 en las islas mayores, 8 × 1 en las restantes y 2 × 2 en Ceuta y Melilla. El puesto nuevo corresponde a Formentera.

Para verificar independientemente los 60 autonómicos se agregaron por comunidad las 50 provincias de los padrones oficiales de [2022](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21724) y [2025](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-25362). Se aplicó a cada una de las 17 comunidades un puesto más otro por cada millón completo conforme a los [arts. 69.5 CE](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a69) y [165.4 LOREG](https://www.boe.es/buscar/act.php?id=BOE-A-1985-11672#acientosesentaycinco). Cataluña pasa de 7.792.611 a 8.146.265 habitantes y de 8 a 9 puestos. Madrid pasa de 6.750.336 a 7.137.031 y de 7 a 8. Las otras quince comunidades mantienen sus cupos. La suma pasa de 58 a 60.

El resultado previsto es **209 + 60 = 269**, frente a 208 + 58 = 266. El decreto convoca la constitución para el 23 de diciembre. Se distingue la composición prevista de los miembros acreditados en un momento determinado. No se pudo volver a abrir la comunicación enlazada del Senado. El cálculo con el BOE contrasta el reparto, sin certificar la relación nominal de senadores.

| ID | Presupuesto verificado | Mínimo |
| --- | --- | ---: |
| 900857 | CE 79.1. Con 269 escaños cubiertos, 134 asistentes no bastan | 135 asistentes |
| 900858 | CE 90.2. Veto, mayoría absoluta de 269 | 135 votos |
| 900859 | CE 159.1. Propuesta de magistrados, 269 × 3/5 = 161,4 | 162 votos |
| 900860 | CE 168.1. Principio de reforma agravada, 269 × 2/3 = 179,33… | 180 votos |
| 900861 | CE 167.3. Petición de referéndum, 269/10 = 26,9 | 27 senadores |

## Hoy estudiamos

[Programa](../hoy-estudiamos/programa.json) con las mismas fechas y orden. Se ajustaron subtítulos, referencias y listas de IDs solo en las siete últimas entradas. Cada examen tiene 20 preguntas activas distintas y cinco aciertos en cada posición. Hay 140 IDs únicos en la semana, con 75 conservados de las 150 preguntas revisadas, 37 nuevos y 28 transversales. Las diez preguntas de la XVI figuran una vez cada una.

| Diciembre de 2026 | Ficha y cambio principal | IDs transversales reutilizados |
| --- | --- | --- |
| 20 | [Elecciones](../hoy-estudiamos/oe5-elecciones.md) · Paridad y doble origen del Senado. Se retiran tablas de divisores y suplencias | 74, 75, 80, 82, 87, 89 |
| 21 | [Estatuto](../hoy-estudiamos/oe5-estatuto.md) · Casos de prerrogativas y compatibilidad en lugar del cómputo del suplicatorio | 67, 68, 69, 70, 84, 86 |
| 22 | [Mesas](../hoy-estudiamos/oe5-mesas.md) · Elecciones y vacantes. Se reduce administración interna | Todos propios |
| 23 | [Grupos](../hoy-estudiamos/oe5-grupos.md) · Escrito, firmantes y plazo ordinario en el Senado. Comisiones | 92, 94, 98 |
| 24 | [Control](../hoy-estudiamos/oe5-control.md) · Llamamiento, secreto, investigación, confianza y censura | 102, 131, 866 |
| 25 | [Iniciativa](../hoy-estudiamos/oe5-iniciativa.md) · Vías, documentación, admisión y toma en consideración | 118, 858 |
| 26 | [Procedimiento](../hoy-estudiamos/oe5-procedimiento.md) · Delegación, revisión, mayoría orgánica y sanción | 107, 109, 110, 113, 116, 769, 784, 788 |

## Validación y duplicidades

- Altas con cuatro opciones distintas, un único acierto, explicación y enlace al artículo comprobado en el BOE. Hay 19 de memoria y 31 de formato `inap`, que designa el estilo de redacción. Todas son originales. Dificultad 1 en 12 y 2 en 38. Aciertos A/B/C/D en 13/13/12/12.
- Se contrastaron los enunciados normalizados sin tildes, espacios, signos ni distinción de mayúsculas con todos los registros previos, incluidos los inactivos, y entre altas. Ninguna repetición literal en 278.300 comparaciones externas y 1.225 internas. Se revisaron las coincidencias más próximas de enunciado y respuesta mediante similitud de palabras y de caracteres y búsquedas por concepto. La evaluación semántica es editorial.
- Se reutilizan 102 para el efecto ante tribunales, 900765 para las dos personas de la papeleta senatorial, 788 para ley orgánica y comisión, 109 para urgencia y 769 para decretos legislativos. Se distinguen el Congreso y el Senado en 900870–900875, constitución ordinaria y cómputo especial en 900876 y 900785, y principio y consecuencia de una votación fallida en 784 y 900907. El 900894 aplica las dos fases a un mismo resultado. El 57, inactivo, preguntaba solo por el umbral del Senado.
- Nuevos cruces propuestos para la clasificación múltiple futura, sin alterar etiquetas anteriores, en 900901–900907 y 900910 por iniciativa, fuentes y procedimiento. 900892, 900895–900898 y 900911 enlazan también con gestión financiera.
- Se validaron la carga JSON, los tipos y campos, las posiciones, la integridad de las 35 entradas anteriores, las 42 selecciones disponibles, las rutas de ficha y la exclusión de inactivos. Se comprobó que las fichas y altas no contienen referencias a materiales privados. Las validaciones son de datos y selección. No se ejecutaron clientes móviles ni despliegues.

## Altas y fuente de comprobación

Las altas 900892–900895, 900900–900902 y 900908–900911 tienen correspondencias en el contraste indirecto. En especial, 900893, 900909, 900910 y 900911 se tratan como complementos acotados, sin extrapolar preguntas a capítulos completos de sus leyes.

| ID | Enunciado original | Fundamento verificado |
| --- | --- | --- |
| 900862 | Una candidatura al Congreso incluye cinco mujeres y cinco hombres. Los dos primeros puestos corresponden a mujeres y los dos últimos a hombres. ¿Qué exige la LOREG? | [LO 5/1985, del Régimen Electoral General, art. 44 bis.1](https://www.boe.es/buscar/act.php?id=BOE-A-1985-11672#acuarentaycuatrobis) |
| 900863 | Una lista al Congreso termina su relación de titulares con un hombre. Conforme a la regla de alternancia, ¿cómo debe comenzar la relación de suplentes? | [LO 5/1985, del Régimen Electoral General, art. 44 bis.2 y 5](https://www.boe.es/buscar/act.php?id=BOE-A-1985-11672#acuarentaycuatrobis) |
| 900864 | ¿Qué representación corresponde en el Congreso a Ceuta y a Melilla? | [Constitución Española, art. 68.2](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a68) |
| 900865 | Respecto de los españoles que se encuentran fuera de España, ¿qué obligación recoge el artículo 68.5 de la Constitución? | [Constitución Española, art. 68.5](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a68) |
| 900866 | Un secretario de Estado compatibiliza legalmente su cargo con un escaño en el Congreso. ¿Qué régimen retributivo permite la Ley 3/2015? | [Ley 3/2015, reguladora del ejercicio del alto cargo de la AGE, art. 13.2.b](https://www.boe.es/buscar/act.php?id=BOE-A-2015-3444#a13) |
| 900867 | Además de proteger las opiniones de cada parlamentario en el ejercicio de sus funciones, ¿qué garantía reconoce expresamente la Constitución a las Cortes Generales como institución? | [Constitución Española, art. 66.3](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a66) |
| 900868 | ¿Qué órgano rector del Congreso ostenta la representación colegiada de la Cámara en los actos a los que asiste? | [Reglamento del Congreso, art. 30.1](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art30) |
| 900869 | ¿En qué momento elige el Pleno la primera Mesa del Congreso de la legislatura? | [Reglamento del Congreso, art. 36.1](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art36) |
| 900870 | Al elegir las cuatro Vicepresidencias del Congreso, ¿cómo se combinan la votación y el número de nombres por papeleta? | [Reglamento del Congreso, art. 37.2](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art37) |
| 900871 | En la elección de las Secretarías del Congreso, la Mesa de edad propone proclamar a las cuatro personas más votadas en una sola votación. ¿Se ajusta al Reglamento? | [Reglamento del Congreso, art. 37.2](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art37) |
| 900872 | Dos candidatos empatan en el puesto decisivo para la cuarta Secretaría del Congreso. ¿Cómo se resuelve el empate? | [Reglamento del Congreso, art. 37.3](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art37) |
| 900873 | Queda vacante una Vicepresidencia del Congreso en mitad de la legislatura. ¿Cómo debe cubrirse? | [Reglamento del Congreso, art. 38](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art38) |
| 900874 | ¿Cómo se eligen las dos Vicepresidencias del Senado? | [Reglamento del Senado, art. 8.1](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a8) |
| 900875 | Tres aspirantes a la Presidencia del Senado empatan en primer lugar y ninguno alcanza la mayoría absoluta. ¿Quién participa como candidato en la nueva votación? | [Reglamento del Senado, art. 7.2](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a7) |
| 900876 | Como regla ordinaria, ¿en qué plazo y ante quién se entrega la relación de miembros para constituir grupo parlamentario en el Senado? | [Reglamento del Senado, art. 28.1](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a28) |
| 900877 | La relación nominal de un nuevo grupo del Senado indica denominación, portavoz y posibles sustitutos. Solo la firma el portavoz. ¿Qué falta para cumplir el Reglamento? | [Reglamento del Senado, art. 28.1](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a28) |
| 900878 | Un senador deja transcurrir el plazo de incorporación sin integrarse en un grupo de denominación específica. ¿Qué situación le corresponde? | [Reglamento del Senado, art. 30.1](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a30) |
| 900879 | Un senador pretende mantener su pertenencia a dos grupos territoriales dentro del mismo grupo parlamentario. ¿Qué límite establece el Reglamento? | [Reglamento del Senado, art. 32.1](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a32) |
| 900880 | ¿Qué clasificación establece el Reglamento del Senado para las comisiones de la Cámara? | [Reglamento del Senado, art. 49.1](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a49) |
| 900881 | Se reúne de nuevo la Cámara tras un período de actuación de su Diputación Permanente. ¿De qué debe darle cuenta esta última? | [Constitución Española, art. 78.4](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a78) |
| 900882 | En las sesiones plenarias del Senado, ¿qué modalidad queda exceptuada de la autorización individual de voto electrónico remoto prevista en el artículo 92.3? | [Reglamento del Senado, art. 92.3](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a92) |
| 900883 | Para investigar un asunto de interés público que afecta a ambas Cámaras, ¿qué permite la Constitución? | [Constitución Española, art. 76.1](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a76) |
| 900884 | ¿En qué dos supuestos prohíbe expresamente el Reglamento del Congreso la votación secreta? | [Reglamento del Congreso, art. 85.1](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art85) |
| 900885 | En una votación pública por llamamiento del Congreso, ¿cómo se fija el orden y quién vota al final? | [Reglamento del Congreso, art. 86](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art86) |
| 900886 | Se ha acordado una votación secreta por papeletas en el Congreso. ¿Qué actuación es compatible con el secreto? | [Reglamento del Congreso, art. 87.1-2](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art87) |
| 900887 | En el Senado ha de votarse la designación de un cargo que no se provee automáticamente conforme al Reglamento. ¿Qué modalidad corresponde? | [Reglamento del Senado, art. 97.1](https://www.boe.es/buscar/act.php?id=BOE-A-1994-10830#a97) |
| 900888 | El Congreso rechaza una moción de censura en octubre. ¿A quién afecta la prohibición constitucional de presentar otra durante ese mismo período de sesiones? | [Constitución Española, art. 113.4](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a113) |
| 900889 | ¿Qué vocales del Consejo General del Poder Judicial elige cada Cámara por mayoría de tres quintos de sus miembros? | [LO 6/1985, del Poder Judicial, art. 567.2](https://www.boe.es/buscar/act.php?id=BOE-A-1985-12666#aquinientossesentaysiete) |
| 900890 | ¿Por cuánto tiempo designan las Cortes Generales a los consejeros del Tribunal de Cuentas? | [LO 2/1982, del Tribunal de Cuentas, art. 30.Uno](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11584#atreinta) |
| 900891 | En una renovación sujeta a la regla de presencia equilibrada del Tribunal de Cuentas, el Congreso designa a cuatro mujeres y dos hombres y el Senado a cuatro hombres y dos mujeres. ¿Se cumple la ley? | [LO 2/1982, del Tribunal de Cuentas, art. 30.Dos](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11584#atreinta) |
| 900892 | ¿Por delegación de quién examina el Tribunal de Cuentas la Cuenta General del Estado y de qué plazo dispone según su ley orgánica? | [LO 2/1982, del Tribunal de Cuentas, art. 10](https://www.boe.es/buscar/act.php?id=BOE-A-1982-11584#adiez) |
| 900893 | Tras la comparecencia de la persona propuesta para presidir el Consejo de Transparencia y Buen Gobierno, ¿a quién corresponde refrendar el nombramiento? | [Ley 19/2013, de transparencia, acceso a la información pública y buen gobierno, art. 37.1](https://www.boe.es/buscar/act.php?id=BOE-A-2013-12887#a37) |
| 900894 | Para elegir al Defensor del Pueblo, una candidatura logra tres quintos del Congreso y mayoría absoluta del Senado, sin llegar en este a tres quintos. ¿Cuándo bastan esos apoyos? | [LO 3/1981, del Defensor del Pueblo, art. 2.Cuatro y Cinco](https://www.boe.es/buscar/act.php?id=BOE-A-1981-10325#asegundo) |
| 900895 | En el Pleno del Congreso se vota el proyecto de Presupuestos Generales del Estado, sin veto del Senado. ¿Qué mayoría basta para aprobarlo? | [Reglamento del Congreso, art. 79.1 y Constitución Española, arts. 79.2 y 134.1](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art79) |
| 900896 | ¿Qué exige la Constitución para establecer un beneficio fiscal que afecte a un tributo del Estado? | [Constitución Española, art. 133.3](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a133) |
| 900897 | ¿A quién exige expresamente el artículo 135.3 de la Constitución autorización por ley para emitir deuda pública o contraer crédito? | [Constitución Española, art. 135.3](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a135) |
| 900898 | Se plantea intervenir empresas por exigencias del interés general y planificar la actividad económica general del Estado. ¿Qué instrumento prevé la Constitución para ambas medidas? | [Constitución Española, arts. 128.2 y 131.1](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a128) |
| 900899 | Se cumplen los requisitos del artículo 115 de la Constitución y el presidente del Gobierno propone disolver únicamente el Senado. ¿Qué alcance puede tener el decreto del Rey? | [Constitución Española, art. 115.1](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a115) |
| 900900 | En la sesión constitutiva del Congreso, ¿quiénes ocupan provisionalmente las Secretarías junto a la Presidencia de edad? | [Reglamento del Congreso, art. 2](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art2) |
| 900901 | Una asamblea legislativa autonómica decide presentar directamente una proposición de ley estatal por la vía parlamentaria. ¿A qué órgano debe remitirla? | [Constitución Española, art. 87.2](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a87) |
| 900902 | ¿Cuál de estas propuestas podría impulsarse mediante iniciativa legislativa popular si cumple los demás requisitos legales? | [Constitución Española, art. 87.3](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a87) |
| 900903 | ¿Qué documentación debe acompañar a las proposiciones de ley según el artículo 124 del Reglamento del Congreso? | [Reglamento del Congreso, art. 124](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art124) |
| 900904 | Una Cámara ha delegado en una comisión legislativa permanente la aprobación de un proyecto. Según la Constitución, ¿qué facultad conserva el Pleno? | [Constitución Española, art. 75.2](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a75) |
| 900905 | El Gobierno ha publicado el decreto legislativo que desarrolla íntegramente una delegación. Queda un mes del plazo concedido. ¿Puede usar la misma habilitación para publicar otra regulación de la materia? | [Constitución Española, art. 82.3](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a82) |
| 900906 | Se presentan enmiendas al articulado de un proyecto. ¿En cuáles exige el Reglamento del Congreso incluir el texto concreto que se propone? | [Reglamento del Congreso, art. 110.4](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art110) |
| 900907 | El Congreso no consigue levantar de inmediato el veto del Senado a un proyecto ordinario. Pasados dos meses desde el veto, en la segunda votación hay más votos en contra que a favor. ¿Qué ocurre? | [Reglamento del Congreso, art. 122.2](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#art122) |
| 900908 | Tras las consultas y la propuesta del Rey, ¿ante quién expone el candidato su programa político y solicita la confianza para formar Gobierno? | [Constitución Española, art. 99.2](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a99) |
| 900909 | Se pretende alterar los límites entre dos provincias que son circunscripciones electorales. ¿Qué aprobación exige la Constitución para modificar esos límites? | [Constitución Española, art. 141.1](https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a141) |
| 900910 | Tras unas elecciones generales, el Gobierno continúa en funciones y aún tiene pendiente ejercer una delegación legislativa de las Cortes. ¿Qué efecto produce esta situación? | [Ley 50/1997, del Gobierno, art. 21.6](https://www.boe.es/buscar/act.php?id=BOE-A-1997-25336#a21) |
| 900911 | El Congreso concede una subvención a un grupo parlamentario en los términos del Reglamento de la Cámara. ¿Cómo la trata la Ley General de Subvenciones? | [Ley 38/2003, General de Subvenciones, art. 4.d](https://www.boe.es/buscar/act.php?id=BOE-A-2003-20977#a4) |
