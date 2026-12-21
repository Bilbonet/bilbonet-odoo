# Especificaciones del módulo

Esta carpeta contiene la fuente de verdad funcional del módulo. En ella se documenta qué
debe hacer el módulo, por qué existe cada comportamiento y qué decisiones condicionan su
implementación.

## Preparación y evolución del método

La skill general `odoo-sdd` inicializa esta estructura en un módulo ya creado o adapta
una estructura existente al método compartido. Los generadores de módulos de cada
versión se encargan del esqueleto del addon.

Las plantillas canónicas están en el harness general, bajo
`.bbn/odoo-harness/skills/odoo-sdd/assets/specs/`. Los documentos del módulo son copias
editables propias. Actualizar el harness no los modifica automáticamente: aplica
`odoo-sdd` cuando quieras adaptarlos.

La adaptación conserva los requisitos, decisiones, identificadores, estados y evidencia
de verificación. Las diferencias que afecten a requisitos aprobados necesitan una
decisión explícita; actualizar el método no constituye una nueva aprobación ni una
verificación funcional.

Cuando la petición solo inicializa o adapta la documentación SDD de un addon existente
al método compartido, aplica la excepción de odoo-git-workflow: actualiza la
documentación directamente en la rama principal de la versión Odoo del repositorio, tras
comprobar la rama y el trabajo pendiente. No requiere una rama nueva, change spec, PR ni
ciclo de aprobación funcional. La petición autoriza esta adaptación documental; los
cambios quedan sin commit ni push salvo solicitud expresa. Conserva el trabajo ajeno y
señala cualquier impedimento para usar esa rama sin afectarlo. Esta excepción no incluye
crear el addon ni definir cambios funcionales o modificar código.

SDD define el comportamiento antes de implementarlo. El ciclo TDD de escribir una prueba
que falle, implementar y refactorizar no se exige por este método. Las pruebas,
instalaciones, actualizaciones y operaciones de base de datos se ejecutan según la
autorización y política del workspace activo.

## Idioma de las especificaciones

Redacta en español el contrato, las especificaciones de cambios, los escenarios, los
criterios de aceptación, los planes y resultados de verificación y las decisiones
arquitectónicas, también al actualizar una especificación en inglés. El código y la
documentación del addon se redactan en inglés, incluidos los comentarios, docstrings,
textos fuente de Odoo, AGENTS.md y fragmentos readme/. Conserva los nombres técnicos,
rutas, claves del frontmatter y estados como status: draft o approved.

## Tipos de especificación

- module-contract.md documenta el contexto estable del módulo: propósito, límites,
  actores, conceptos de dominio, invariantes, integraciones y restricciones.
- Las change specs de changes/ definen el comportamiento de una funcionalidad nueva o
  modificada intencionadamente. Cada cambio funcional coherente se mantiene en una misma
  change spec, con profundidad proporcional a su impacto.
- Las decisiones de decisions/ documentan elecciones arquitectónicas relevantes,
  alternativas y consecuencias de compatibilidad. No sustituyen los requisitos
  funcionales.
- Los ficheros de templates/ son puntos de partida para crear nuevas change specs y
  decisiones. Deben copiarse antes de rellenarse.

## Qué debe guardarse en changes/

Una change spec es un acuerdo sobre los requisitos funcionales y la implementación de un
cambio coherente. No es un historial de commits de Git, una lista de tareas técnicas ni
una copia de todas las conversaciones con la IA.

Crea o actualiza una change spec cuando cambie el comportamiento previsto, por ejemplo:

- añadir una nueva capacidad para usuarios o integraciones;
- cambiar un flujo de negocio o un resultado observable;
- cambiar permisos, límites de seguridad o reglas de datos;
- cambiar un contrato de integración, una migración o una restricción de compatibilidad;
- corregir un defecto cambiando intencionadamente el comportamiento descrito por la
  especificación actual.

No crees una nueva change spec para cambios de formato, documentación aislada,
refactorizaciones internas que mantengan el comportamiento o cambios únicamente de
tests. Si una corrección restaura un comportamiento que ya está descrito en una spec
existente, actualiza o referencia esa spec en lugar de crear un registro duplicado.

Una corrección sin acuerdo funcional previo no queda exenta por llamarse «bugfix»: si el
comportamiento esperado no está definido, documenta el acuerdo necesario con el núcleo
breve o ampliado según su riesgo.

## Especificación vigente

Mantén cada spec como una definición coherente del acuerdo vigente. La conversación
sirve para afinar ese acuerdo: incorpora sus conclusiones como requisitos claros, sin
transcribir respuestas ni atribuir opiniones al usuario. Cuando una decisión cambie de
forma acordada, reescribe los requisitos, criterios, escenarios y plan afectados,
elimina contradicciones y retira propuestas descartadas. No añadas una corrección al
final dejando vigente el texto anterior. Los cambios de alcance aprobado siguen las
reglas de aprobación del método.

No añadas bitácoras de conversación, cronologías de cambios de opinión ni secciones de
historial con una fecha por modificación. Conserva los metadatos mínimos de la
plantilla, incluida created, y los identificadores y estados útiles. El historial de
edición puede consultarse en Git cuando esté disponible.

Conserva la evidencia de verificación necesaria para distinguir lo comprobado de lo
pendiente. Si una comprobación anterior deja de ser aplicable, indícalo con una nota
breve junto al resultado afectado y señala qué requiere nueva comprobación. Resume
antecedentes solo cuando expliquen una restricción de datos, compatibilidad o migración.
Las decisiones arquitectónicas conservan la opción vigente, su justificación y
consecuencias útiles, con alternativas solo cuando ayuden al mantenimiento; no son un
registro de quién dijo qué.

Al adaptar documentos existentes dentro del alcance solicitado, consolida el texto
afectado con estas reglas sin perder requisitos vigentes ni evidencia útil. No limpies
todo el archivo histórico de specs como efecto de actualizar el método.

## Profundidad proporcional al cambio

Mantén un único método y una única plantilla adaptable. El objetivo es acordar,
implementar y verificar el cambio, no completar todos los apartados. Ajusta la
profundidad al riesgo y a la incertidumbre, no al número de líneas de código.

| Situación                                                           | Tratamiento                                                                                                               |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Mantenimiento que conserva o restaura un comportamiento ya acordado | No crear una spec nueva; referenciar o actualizar la existente cuando corresponda y registrar la verificación pertinente. |
| Cambio funcional acotado, conocido y de bajo riesgo                 | Usar el núcleo breve de templates/change.md.                                                                              |
| Cambio con incertidumbre o impacto significativo                    | Ampliar la misma spec con las secciones y escenarios necesarios.                                                          |

La IA elige la profundidad a partir de la petición y del contexto comprobado, sin exigir
una clasificación formal ni una aprobación adicional del formato. Si aparece un riesgo o
una duda relevante, amplía el mismo documento antes de implementar la parte afectada. Si
cambian los requisitos aprobados, vuelve a obtener aprobación para ese cambio de
alcance.

### Núcleo breve

Todas las change specs conservan el frontmatter de la plantilla y contienen:

- **Cambio y límites:** necesidad, comportamiento esperado y límites relevantes, sin
  repetirlos como problema, objetivo y alcance separados.
- **Criterios de aceptación:** resultados observables suficientes para comprobar el
  cambio; sin un número fijo ni duplicación obligatoria en escenarios.
- **Impacto en Odoo:** áreas afectadas y restricciones pertinentes comprobadas, sin un
  formulario de modelos, campos, vistas y demás áreas no afectadas.
- **Pruebas manuales y aprobación:** lista única de pruebas ligadas a los criterios, con
  título, acción, resultado esperado y dos casillas excluyentes, «Realizada
  correctamente» y «No se realiza ahora». Incluye la conformidad del usuario. En draft
  deja las casillas vacías salvo evidencia o decisión previa aplicable.
- **Pruebas automatizadas:** decisión y resultados. Por defecto, no solicitadas y no
  ejecutadas; solo se ejecutan con autorización explícita aplicable.

### Cuándo ampliar

Revisa especialmente permisos y reglas de registro, uso de sudo(), aislamiento
multicompañía, integridad o conservación de datos, cálculos contables o de stock,
instalación/actualización/migraciones, integraciones, contratos externos y cambios
transversales. Una modificación mínima en estas áreas puede necesitar una spec ampliada.
El alcance ambiguo y las alternativas con consecuencias distintas también requieren más
detalle.

Añade solo los apartados que aclaren el acuerdo o sus riesgos:

- Actores y permisos, con acciones permitidas y denegadas relevantes.
- Escenarios funcionales Dado/Cuando/Entonces para precondiciones, variantes, errores o
  límites que no queden claros en los criterios.
- Desglose del impacto en seguridad/multicompañía, datos, migraciones, integraciones u
  otras áreas afectadas.
- Riesgos, medidas necesarias y puntos abiertos cuyo aplazamiento se haya acordado.
- Referencias a decisions/ cuando exista una elección arquitectónica duradera, no para
  cada elección técnica rutinaria.

Puedes separar problema, objetivo o fuera de alcance si mejora la comprensión. No añadas
apartados vacíos ni cadenas de «No aplica», ni dupliques un requisito solo para cubrir
dos formatos. La concisión nunca justifica omitir una regla relevante o afirmar que no
hay impacto sin comprobarlo.

### Ejemplos de profundidad

Ejemplo ilustrativo de spec breve, suponiendo que ya se ha comprobado la existencia del
campo y el alcance de la vista:

```markdown
---
id: change-2026-10-06-show-reference
title: "Mostrar la referencia existente en el listado"
status: draft
module: "<module_name>"
created: 2026-10-06
---

## Cambio y límites

Mostrar la referencia existente en el listado para identificar los registros. No añadir
campos ni modificar cómo se guarda o edita la referencia.

## Criterios de aceptación

- **CA1 — Referencia visible.** Cada fila muestra la referencia del registro si existe.
  Las referencias vacías se muestran en blanco.
- **CA2 — Edición y acceso conservados.** Se mantienen la edición existente y los
  permisos de acceso vigentes.

## Impacto en Odoo

Vista de listado existente; campo ya disponible. Sin nuevos modelos ni permisos.

## Pruebas manuales y aprobación

Marca como máximo una casilla por prueba. Usa **Realizada correctamente** si obtienes el
resultado esperado, o **No se realiza ahora** si decides aplazarla. El motivo es
opcional. Deja ambas vacías si está pendiente o falla, y comunica los fallos por chat o
en Ajustes pendientes. Da tu conformidad cuando termines.

- **M1 — Mostrar la referencia de cada registro.** Abre el listado con referencias
  rellenas y vacías → cada fila muestra su valor o queda vacía. Comprueba: CA1.
  - [ ] Realizada correctamente
  - [ ] No se realiza ahora
- **M2 — Conservar la edición de la referencia.** Edita la referencia como antes → la
  edición funciona como antes. Comprueba: CA2.
  - [ ] Realizada correctamente
  - [ ] No se realiza ahora
- **M3 — Conservar los permisos de acceso.** Accede al listado con los roles afectados →
  se respetan los permisos vigentes. Comprueba: CA2.
  - [ ] Realizada correctamente
  - [ ] No se realiza ahora

**Conformidad del usuario:** pendiente.

## Pruebas automatizadas

**Decisión:** no solicitadas; no se ejecutan por defecto. **Resultado:** no ejecutadas.
```

En cambio, una aprobación con distintos roles y compañías ampliaría ese mismo núcleo con
actores y permisos, escenarios de aprobación y denegación, aislamiento entre compañías y
efectos sobre el estado o los datos. El plan comprobaría esos criterios, no solo que
aparezca el botón. Una decisión aparte sería necesaria únicamente si hay una elección
arquitectónica que conservar.

## Análisis del ecosistema Odoo

Antes de cerrar una propuesta, investiga cómo encaja el cambio en el entorno existente
de la versión activa. Parte del flujo solicitado y sigue sus relaciones solo hasta
entender los mecanismos reutilizables, efectos y riesgos relevantes. Este análisis forma
parte de la preparación habitual; no es una auditoría previa de todo Odoo ni exige otro
documento o aprobación.

- Sitúa el flujo en el módulo y su contexto real: manifest, dependencias, extensiones y
  puntos de entrada relacionados. Resuelve los enlaces de addons y consulta el código de
  la versión activa. Que un addon exista en el árbol de fuentes no demuestra que esté
  instalado ni configurado; señala ese límite cuando condicione la propuesta, sin
  consultar bases de datos sin autorización.
- Comprueba qué permiten ya Odoo y los addons disponibles en ese entorno: configuración,
  flujos, modelos y puntos de extensión. Antes de proponer un módulo propio o una
  dependencia, identifica la carencia concreta. No presupongas que una dependencia nueva
  está disponible o autorizada.
- Sigue los efectos pertinentes sobre otros procesos: herencias y sobreescrituras,
  cálculos, automatizaciones, permisos, compañías, datos existentes o contratos de
  integración. Revisa las áreas que el cambio realmente alcanza; no enumeres todas las
  áreas del ecosistema ni extrapoles lo observado a otras versiones.

### Revisión crítica de la propuesta

Contrasta el resultado esperado con los casos que puedan cambiar la solución o descubrir
una omisión. Según el flujo, puede ser relevante quién actúa y sobre qué registros,
estados y transiciones, cancelación o reversión, operaciones por lotes o concurrentes,
datos anteriores y otras vías de entrada existentes. Selecciona los casos por su
relación con el cambio y sus consecuencias; no hagas obligatoria cada variante ni
conviertas posibilidades hipotéticas en requisitos.

Por ejemplo, al añadir una validación a una confirmación, comprueba si los flujos
relacionados llaman al mismo mecanismo o lo sobreescriben, y si la cancelación debe
revertir algún efecto. Un cambio visual acotado puede necesitar únicamente comprobar el
campo y la vista heredada que se están modificando.

Lleva a la conversación los hallazgos que revelen una decisión, contradicción, riesgo o
límite material: qué has observado, qué consecuencia tiene y qué opción recomiendas.
Resuelve las cuestiones relacionadas en la preparación guiada existente. Investiga
primero lo accesible; pregunta por las decisiones de negocio o por los datos necesarios
que no puedas obtener con la autorización vigente.

Incorpora lo acordado en Cambio y límites, Criterios de aceptación, Impacto en Odoo y
las comprobaciones correspondientes. Referencia los mecanismos relevantes sin volcar el
inventario de código ni crear una matriz obligatoria de impactos. Si no aparecen
decisiones nuevas, continúa con la spec breve sin pedir confirmar el análisis. Amplía
solo por hallazgos o incertidumbres materiales y conserva los límites de lo no
comprobado.

## Solución más sencilla y ampliaciones de alcance

Por defecto, busca y recomienda la solución más sencilla, mantenible y comprensible que
cumpla el alcance acordado. Comprueba primero qué ofrecen la versión activa de Odoo y el
módulo: ORM, campos y sus atributos, restricciones, permisos, reglas de registro,
vistas, acciones y puntos de extensión existentes. Apóyate en los hallazgos del análisis
del ecosistema para elegir entre configuración, extensión del mecanismo existente o
desarrollo propio. Reutiliza el mecanismo adecuado antes de añadir lógica propia,
dependencias, capas o abstracciones. Explica la elección y sus límites en Impacto en
Odoo; no exijas una comparativa de alternativas cuando la opción sea clara. Valora la
claridad y el mantenimiento del conjunto; tener menos líneas no demuestra que una
solución sea más sencilla.

Delimita los usos y vías de entrada que necesita el cambio. Una petición sobre la
interfaz no incorpora automáticamente una integración externa ni obliga a crear una API.
Detectar una variante posible tampoco la convierte en requisito. Propón cobertura
adicional solo ante un caso relevante o un riesgo concreto, sin enumerar escenarios
hipotéticos para justificar más desarrollo.

Si los mecanismos existentes no bastan y cubrir un escenario exige piezas propias
adicionales o una complejidad relevante, plantea la decisión antes de incorporarlas como
requisitos o implementarlas, también si se descubre durante la implementación. Explica
brevemente:

- Qué resuelve la opción más sencilla y cuál es su límite concreto.
- Qué escenario exige ampliarla, si forma parte del alcance acordado y qué consecuencia
  tiene dejarlo sin cubrir.
- Qué piezas adicionales harían falta y su coste de desarrollo, mantenimiento y
  comprobación. Describe el esfuerzo cualitativamente si no hay base para estimar horas
  o importes; no inventes cifras.
- Qué opción recomiendas y qué decisión necesita el usuario: asumir ese coste, acotar o
  aplazar el escenario, o revisar el requisito cuando sea necesario.

Espera esa decisión para la parte afectada y continúa el trabajo independiente ya
autorizado. Aprovecha decisiones y autorizaciones previas para el mismo alcance y coste;
no pidas aprobar cada elección técnica rutinaria ni cada uso normal del ORM. Documenta
el alcance elegido en Cambio y límites y el mecanismo y las ampliaciones acordadas en
Impacto en Odoo, sin añadir un formulario nuevo. Amplía criterios y comprobaciones
únicamente para la cobertura acordada.

La sencillez debe respetar los permisos, la seguridad y la integridad exigidos por el
acuerdo. Un comportamiento de la vista o un onchange no acredita por sí solo una
garantía del modelo. Si una regla debe cumplirse también desde importaciones, RPC u
otras vías existentes, busca primero el mecanismo de servidor de Odoo que la garantice;
esto no implica crear una integración nueva. Si hace falta desarrollo adicional, explica
la carencia y consulta su coste y el alcance antes de continuar. Si se descarta esa
ampliación, acuerda un alcance viable y declara sus límites; no presentes la garantía
original como cumplida ni conviertas una protección necesaria en una mejora opcional.

Aplica este criterio al preparar, revisar e implementar specs y al procesar Ajustes
pendientes. Conserva los acuerdos funcionales existentes; simplificar o ampliar su
comportamiento requiere resolver la diferencia con el usuario.

## Ciclo de estados recomendado

draft -> approved -> implementing -> verified -> superseded

El ciclo representa el flujo de colaboración:

1. El usuario describe el cambio en un prompt o copia la plantilla templates/change.md.
2. La IA lee module-contract.md y solo las specs relevantes, comprueba los hechos
   accesibles y conversa sobre las decisiones necesarias antes del primer borrador. Con
   las respuestas, crea o ajusta una change spec con estado draft.
3. El usuario revisa el comportamiento, los límites y los criterios de aceptación, junto
   con los escenarios y riesgos cuando sean necesarios. Puede editar el fichero
   directamente o pedir a la IA que lo revise.
4. El usuario aprueba explícitamente los requisitos. Solo entonces el estado debe pasar
   a approved.
5. La IA implementa el comportamiento aprobado y puede establecer el estado
   implementing.
6. El usuario registra las pruebas superadas y las que decide aplazar, y da su
   conformidad explícita. La IA revisa el encaje final, la cobertura y las condiciones
   de cierre de Pruebas manuales y aprobación antes de pasar a verified. Si queda algo
   pendiente que impide el cierre, conserva implementing.
7. Si un cambio posterior sustituye ese comportamiento, se crea la nueva spec y la
   anterior pasa a superseded.

Normalmente una misma change spec se mantiene durante todo su ciclo de vida. No crees un
fichero nuevo para cada prompt, cada paso de implementación, cada commit o cada
comentario de revisión.

Los estados describen el trabajo, no imponen una ronda de preguntas por cada transición.
El usuario puede aprobar los requisitos e indicar que se implementen en un mismo
mensaje. No repitas la aprobación para el mismo alcance ni las autorizaciones ya
concedidas. La preparación de una spec no autoriza su implementación; tampoco la
aprobación autoriza por sí sola pruebas, operaciones de base de datos o mutaciones Git
fuera de lo solicitado y la política vigente.

## Flujo mediante prompts o manual

Ambas formas son válidas.

### Opción recomendada: pedir a la IA que cree el borrador

Por ejemplo:

```text
Quiero añadir una funcionalidad para que los usuarios puedan archivar
registros de forma reversible.

Crea una change spec en specs/changes/ usando templates/change.md.
Parte del núcleo breve y amplía solo lo que requieran el riesgo y las dudas
reales. Aprovecha el contexto existente y agrupa las preguntas necesarias.
Antes del primer borrador, plantéame las decisiones que falten para acordarlas.
Redacta los criterios y las pruebas manuales de forma breve y práctica.

Déjala en status: draft. No implementes todavía el código.
```

La IA puede crear un fichero como:

```text
specs/changes/change-2026-08-05-reversible-archive.md
```

Después, el usuario revisa el fichero y puede editarlo directamente o pedir cambios a la
IA.

### Opción alternativa: crear o editar el fichero manualmente

El usuario puede copiar templates/change.md dentro de changes/, rellenar los requisitos
y pedir después a la IA que revise la spec. La IA no debe implementarla hasta que el
frontmatter tenga status: approved.

Lo importante no es quién crea el fichero. Lo importante es que el fichero aprobado sea
la fuente de verdad antes de comenzar la implementación.

## Ejemplos de prompts de aprobación e implementación

Después de revisar el borrador:

```text
He revisado specs/changes/change-2026-08-05-reversible-archive.md.
La funcionalidad y los criterios de aceptación son correctos.

Actualiza su estado a approved y, a continuación, implementa únicamente
lo definido en esa spec. Lee también module-contract.md, pero no cargues
toda la carpeta specs/.
```

Si la spec está aprobada pero todavía no se quiere programar:

```text
La spec change-2026-08-05-reversible-archive.md está aprobada.
Todavía no implementes el código.
```

Después de implementar, puedes resolver las pruebas y dar conformidad en un mensaje:

```text
En change-2026-08-05-reversible-archive.md, M1 y M2 han pasado.
Decido dejar M3 sin ejecutar ahora y doy mi conformidad a la implementación.
Registra las decisiones en la spec e indica qué queda sin comprobar.
No he solicitado pruebas automatizadas. Revisa el encaje de la implementación final
con la spec y actualiza solo las diferencias acordadas que sea necesario reflejar.
Comprueba si algún ajuste requiere repetir una prueba o queda algún criterio pendiente
antes de marcar la spec como verified y continuar con el siguiente paso autorizado.
```

## Criterios y pruebas para el responsable del cambio

Asume que el usuario conoce la aplicación y la modificación solicitada. Redacta estos
apartados con lenguaje natural y breve, suficiente para revisar el acuerdo y probarlo.
Conserva el detalle necesario de diseño, restricciones y diagnóstico en las secciones
técnicas; no lo reproduzcas dentro de cada criterio o prueba.

Un criterio dice **qué debe cumplirse**; una prueba dice **qué hacer y qué resultado
comprobar**. Si numeras, usa CA1, CA2, etc. para los criterios y M1, M2, etc. para las
pruebas. Explica esa relación una sola vez en una frase y escribe cada referencia
completa: «Comprueba: CA1, CA3 y CA12», evitando «CA1,3,12». Los identificadores
acompañan a títulos comprensibles. Una prueba puede cubrir varios criterios y un
criterio puede necesitar varias pruebas; superar una prueba no acredita todas las
variantes del criterio.

Cada criterio expresa un resultado concreto en una o dos frases. Cada prueba tiene un
caso reconocible, una acción y un resultado observable. Por ejemplo:

```markdown
- **CA1 — Guardar antes de añadir:** al añadir un parte, la hoja se guarda y mantiene su
  estado.

- **M1 — Guardar la hoja al añadir un parte.** Crea una hoja y pulsa Añadir parte → la
  hoja queda guardada y se abre el alta del parte. Comprueba: CA1.
  - [ ] Realizada correctamente
  - [ ] No se realiza ahora
```

Indica solo los datos o condiciones necesarios para reproducir el caso. Divide una
prueba cuando reúna resultados que puedan fallar o corregirse por separado; no combines
altas, cancelaciones, permisos y concurrencia en un solo caso. Incluye las variantes
pertinentes, sin multiplicar todas las combinaciones de roles, estados, empresas y
dispositivos por defecto. La brevedad no elimina cobertura: comprueba la correspondencia
con los criterios al preparar el plan.

Pide comprobaciones que el usuario pueda realizar y reconocer en la interfaz. Las que
necesiten inspeccionar RPC, comandos ORM o datos internos pertenecen al plan técnico,
con su autorización y resultado reales. No sustituyas una garantía técnica por una
prueba visual que no la demuestra. Si afecta al cierre, explica brevemente qué
comprobación falta y acuerda cómo realizarla.

Usa la indicación breve de la plantilla y mantén las reglas del método en este README.

## Pruebas manuales y aprobación

La aprobación de requisitos (approved) permite implementar el alcance acordado. La
conformidad posterior acepta el resultado y el alcance de la verificación, incluidas las
pruebas aplazadas expresamente por el usuario.

Mantén las pruebas y su resultado juntos en este apartado, después de Impacto en Odoo y
antes de Pruebas automatizadas. Cada prueba incluye título, acción, resultado esperado y
criterios cubiertos. Las dos casillas son excluyentes.

- **Realizada correctamente.** El usuario ha ejecutado la prueba y obtenido el resultado
  esperado. La casilla marcada constituye evidencia suficiente.
- **No se realiza ahora.** El usuario decide aplazar esta prueba para el cierre actual.
  Registra el caso como no ejecutado e identifica la cobertura pendiente si ninguna otra
  comprobación la acredita. El motivo es opcional y se puede anotar junto al caso.
- **Ambas vacías.** La prueba sigue pendiente o ha fallado. Registra o comunica los
  fallos por chat o en Ajustes pendientes. Si aparecen ambas marcadas, aclara el estado
  antes de cerrar.

Registra las decisiones que el usuario identifique explícitamente en la spec o por chat.
Una decisión por chat basta para que la IA marque la casilla correspondiente. Una
confirmación de que todas las pruebas se ejecutaron y pasaron cubre la lista entera.
«Continúa» o el silencio no autoriza a aplazar pruebas ni confirma su resultado. Las
notas, capturas y logs son opcionales salvo cuando una comprobación aplicable los
requiera.

Tras implementar, enlaza a este apartado. Lee las casillas y las incidencias al retomar
el trabajo. Pasa a verified cuando todos los casos manuales estén superados o aplazados
expresamente, conste la conformidad del usuario y se cumplan las demás condiciones de
cierre. Da cuenta de las pruebas aplazadas y de la cobertura que quede sin comprobar,
aunque la spec figure como verified. Un fallo conocido requiere resolución o una
revisión explícita del acuerdo afectado. El aplazamiento de una prueba no lo resuelve ni
sustituye controles obligatorios o pruebas automatizadas solicitadas. Si queda una
condición de cierre pendiente, mantén implementing y señala la condición concreta.
Reutiliza la conformidad ya registrada para el mismo alcance.

En Pruebas automatizadas registra las pruebas solicitadas, su resultado y su evidencia.
Por defecto quedan no solicitadas y no ejecutadas. Si se solicitan, mantén implementing
mientras estén pendientes o fallen. Si una garantía requiere una comprobación técnica
para cerrar, acuerda cómo comprobarla. Conserva los controles técnicos y de repositorio
exigidos por la política aplicable.

En specs anteriores, conserva la casilla única marcada como prueba superada. Una casilla
vacía permanece pendiente salvo decisión explícita de aplazamiento. Cuando actualices el
formato, conserva resultados, decisiones y observaciones existentes. Si un ajuste
invalida una comprobación o cambia el alcance de un aplazamiento, vuelve a evaluar ese
caso y conserva el resto de la evidencia.

## Revisión final de especificación e implementación

Como parte del cierre existente, contrasta el cambio real y su diff con el acuerdo
vigente y la evidencia disponible. También puede solicitarse esta revisión por separado;
esa petición autoriza analizar e informar, no implementar correcciones ni declarar
verificado lo que no se haya comprobado.

- **Cobertura:** comprueba dónde se satisface cada criterio y qué evidencia lo respalda.
  Señala requisitos omitidos, variantes relevantes sin cubrir y evidencia pendiente o
  invalidada. Identifica la cobertura que queda sin comprobar por pruebas aplazadas.
- **Corrección:** revisa que el mecanismo garantice el resultado en las vías exigidas
  por el acuerdo, con sus permisos, estados y datos pertinentes. Una restricción visual
  no demuestra una garantía del modelo. Distingue lo observado al leer código de lo
  ejecutado y del resultado confirmado por el usuario.
- **Coherencia:** contrasta la solución con las decisiones acordadas y los puntos de
  extensión de la versión activa. Busca comportamiento añadido sin acuerdo, complejidad
  innecesaria y posibles regresiones en los flujos relacionados que el cambio alcanza.
  No extiendas la revisión a todo el repositorio.

Resume los hallazgos relevantes y las limitaciones, con referencias concretas al código
o a la spec cuando ayuden a resolverlos. Distingue incumplimientos del acuerdo,
comprobaciones pendientes y mejoras opcionales; no bloquees por mejoras opcionales ni
inventes hallazgos para completar un informe. Si todo encaja, basta una confirmación
breve del alcance revisado y los límites de la comprobación.

No exige otra spec, tabla de trazabilidad, puntuación, lista de tareas o aprobación.
Conserva la suficiencia de las casillas manuales y la conformidad ya registrada; no
pidas evidencia adicional por defecto. La inspección estática no acredita una ejecución
correcta ni autoriza pruebas, actualizaciones u operaciones de base de datos. Aplica las
reglas existentes de cierre para verified y de ajustes menores para consolidar
diferencias acordadas; resuelve las diferencias funcionales sin acuerdo antes de
corregirlas.

## Ajustes menores durante la implementación y las pruebas

Durante estas iteraciones, aplica los ajustes solicitados que conserven el
comportamiento acordado sin actualizar la spec por cada petición ni preguntar si deben
registrarse. Las consultas por sí solas tampoco generan cambios documentales. Valora el
efecto funcional, no las líneas de código: márgenes, colores, etiquetas o disposición de
campos suelen ser ajustes menores; cambiar su obligatoriedad, permisos, datos guardados
o resultados puede alterar el acuerdo. Si el ajuste contradice un requisito explícito,
trátalo como cambio de alcance.

Cuando cambien requisitos, límites o criterios de aceptación, señala la diferencia y
resuelve el alcance antes de implementar la parte afectada. Aprovecha las decisiones y
autorizaciones ya expresadas; pregunta solo si queda algo sin acordar.

Antes de cerrar la validación y continuar con un paso que dependa de ella, aplica la
Revisión final de especificación e implementación. Consolida únicamente las diferencias
acordadas que necesiten reflejarse en requisitos, criterios o instrucciones de prueba;
no añadas un inventario de ajustes ni un historial. Si sigue encajando, deja la spec
como está. Esta revisión pertenece al cierre existente, sin una nueva fase ni otra
aprobación para el mismo alcance. Una diferencia funcional sin acordar requiere
aclaración y no puede aprobarse por haber pasado las pruebas.

Comprueba también la vigencia de la evidencia: si un ajuste afecta a una prueba
superada, señala en ese punto que debe repetirse y conserva las demás evidencias. No
esperes al cierre para advertir una invalidación ya conocida ni exijas repetir toda la
lista por un ajuste que no afecta a sus resultados.

Si el usuario escribió en Ajustes pendientes una nota sobre un ajuste menor ya realizado
que conserva el acuerdo, puedes retirarla al procesarla e informar de su resolución, sin
trasladarla al cuerpo como requisito o historial. Mantén las notas sin resolver y
conserva cualquier decisión funcional o evidencia pertinente. Una petición expresa de
documentar un ajuste prevalece sobre esta regla por defecto.

## Cuando el comportamiento vuelve a cambiar

- Si el cambio todavía se está diseñando, continúa refinando el mismo borrador.
- Si el cambio aprobado se amplía intencionadamente antes de verificarse, actualiza la
  misma spec y vuelve a revisarla antes de continuar.
- Si se trata de una capacidad nueva y distinta, crea una nueva change spec.
- Si el nuevo comportamiento sustituye al contrato anterior, crea una nueva spec y marca
  la antigua como superseded.
- No cambies silenciosamente el código dejando desactualizada la spec aprobada.

## Ajustes pendientes

La plantilla termina con un apartado **Ajustes pendientes** para recoger notas o
dictados del usuario durante la implementación y las pruebas. Es una bandeja de entrada
libre: no exige redacción formal, identificadores, estados por entrada ni campos
obligatorios. El usuario puede añadir observaciones según las descubre y pedir después:
«Revisa los ajustes pendientes de esta especificación».

Cuando reciba esa petición, la IA debe leer la bandeja de la spec relevante, interpretar
las ideas y contrastarlas con los requisitos y el código afectados. Preguntará solo por
ambigüedades relevantes que no pueda resolver con el contexto. Revisar notas autoriza su
incorporación documental; implementar requiere que la petición o los acuerdos vigentes
también autoricen esa acción y ese alcance. Una nota informal no constituye por sí sola
aprobación de nuevos requisitos.

Integra cada punto en el lugar adecuado del mismo documento:

- Los comportamientos acordados, en Cambio y límites, Criterios de aceptación y los
  escenarios afectados, resolviendo contradicciones con el texto anterior.
- Las propuestas sin aprobar y dudas por resolver, en la conversación antes de
  incorporarlas como requisitos. Déjalas en Puntos abiertos solo si el usuario acuerda
  aplazarlas o pide conservar un borrador parcial; indica qué decisión falta sin
  sustituir silenciosamente los requisitos aprobados.
- Los ajustes acordados pendientes de implementación, junto a los requisitos afectados o
  en un apartado de trabajo pendiente cuando ayude a su seguimiento.
- Las comprobaciones manuales y sus resultados, en Pruebas manuales y aprobación; las
  automatizadas y otras comprobaciones técnicas, en Pruebas automatizadas. Conserva la
  evidencia anterior e indica qué deja de ser aplicable o necesita repetirse;
  implementar un ajuste no demuestra que esté verificado.

Retira de Ajustes pendientes cada nota una vez incorporada fielmente, aunque su
resolución continúe pendiente en el apartado de destino. Si solo se procesa una parte,
conserva únicamente la parte no trasladada. Las dudas pueden salir de la bandeja cuando
se resuelvan o se acuerde dejarlas en Puntos abiertos. Para ajustes menores ya
realizados que conservan el acuerdo, aplica la excepción descrita arriba e informa de su
resolución. Para las demás notas, no borres una idea sin haberla incorporado ni
mantengas una copia redundante de las notas procesadas. Una bandeja vacía significa que
no quedan notas por procesar; puede haber decisiones, implementación o verificación
pendientes en el cuerpo de la especificación.

Cuando se solicite implementar los ajustes acordados, actualiza también la documentación
del addon afectada. Actualiza module-contract.md y AGENTS.md solo si cambia su contexto
estable. Aplica las reglas de aprobación, estados y nuevas specs descritas arriba: una
capacidad independiente o un comportamiento que sustituye al contrato anterior puede
requerir otra spec, referenciada desde esta. Mantén implementing mientras falten
criterios por comprobar; si una corrección reabre la verificación de una spec verified,
conserva su evidencia histórica y establece implementing hasta completar las
comprobaciones pertinentes.

Puedes revisar los ajustes por grupos relacionados o individualmente cuando un fallo
impida continuar. Al terminar, informa qué notas se han incorporado, qué se ha
implementado y qué decisiones o comprobaciones siguen pendientes.

## Preparación guiada de la especificación

Antes de redactar o entregar el primer borrador de un cambio, utiliza el análisis del
ecosistema y la revisión crítica de la propuesta para conversar sobre las decisiones
abiertas relevantes, los supuestos funcionales que necesiten aceptación y las
debilidades detectadas. Lleva a la conversación las áreas que requieren una decisión; no
dejes estas cuestiones únicamente dentro del documento esperando que el usuario las
descubra al leerlo.

Agrupa cuestiones relacionadas en rondas breves. Explica el caso concreto, sus
consecuencias y las opciones útiles; recomienda una cuando el contexto lo permita.
Distingue aclaraciones necesarias, problemas que conviene cubrir y mejoras opcionales
que amplían el alcance. Propón mejoras solo cuando estén directamente relacionadas y
aporten valor claro o eviten un problema probable.

Incorpora las respuestas a los requisitos, criterios y pruebas y continúa preguntando
solo si revelan nuevas decisiones relevantes. No recorras los apartados pidiendo
confirmación ni repitas acuerdos. Si la petición está completamente definida, presenta
el borrador directamente, sin fabricar preguntas.

Por defecto, el primer borrador recoge las decisiones ya tratadas y resueltas. La
petición de una especificación no implica querer un borrador con decisiones pendientes.
Puedes conservar puntos abiertos cuando el usuario lo pida o acuerde explícitamente
aplazarlos, incluido un borrador parcial solicitado para discutirlos. Resolver estas
decisiones no equivale a aprobar la especificación completa.

Si se acuerda dejar puntos abiertos, sitúa su apartado antes de Criterios de aceptación,
explica cada cuestión antes de referenciarla e indica qué parte queda condicionada. Los
criterios deben describir el acuerdo vigente; no conviertas opciones recomendadas sin
decidir en requisitos aparentemente cerrados. Conserva las dudas técnicas no comprobadas
con su límite de evidencia; compruébalas cuando sea posible y plantea al usuario las
decisiones funcionales que se deriven.

Acompaña el documento con un resumen breve del comportamiento y los límites acordados,
las decisiones tomadas y cualquier punto todavía abierto, indicando su efecto sobre la
implementación. El resumen facilita la revisión; el documento conserva el acuerdo
completo. La conversación no aprueba requisitos por sí sola: mantén las reglas de
aprobación explícita del método.

## Reglas de lectura y preguntas para la IA

La IA debe leer únicamente la especificación relevante para la tarea actual. No debe
cargar automáticamente toda la carpeta specs/.

Antes de preguntar, aprovecha la petición, el contrato, los acuerdos anteriores y el
código relevante. Comprueba los hechos técnicos accesibles en el módulo; no traslades al
usuario preguntas que puedas resolver con esa lectura. El código describe la
implementación actual, pero no demuestra por sí solo aprobación de los requisitos ni
verificación funcional.

Pregunta solo por dudas cuya respuesta pueda cambiar el comportamiento, el alcance, la
seguridad, la integridad de datos, la compatibilidad o la solución. Agrupa las dudas
relacionadas en una ronda cuando sea posible, sin una pregunta por cada apartado ni
preguntas redundantes. Si hay información suficiente, redacta directamente el borrador
dentro del alcance autorizado. No inventes reglas de negocio ni ocultes incertidumbres
para mantener la spec breve.

Construye module-contract.md progresivamente con hechos estables útiles. No reconstruyas
todo el módulo ni exijas resolver información ajena al cambio. Actualízalo solo cuando
cambie el contexto estable relevante.

Mantén AGENTS.md centrado en contexto estable y reutilizable del módulo, restricciones,
invariantes, riesgos e instrucciones de trabajo. Actualízalo solo cuando cambie ese
contexto estable o la navegación del módulo. No copies en AGENTS.md el contrato
funcional, las especificaciones de funcionalidades ni el historial de cambios.

No inventes información funcional que no haya sido especificada. Plantea las dudas
relevantes durante el análisis y resuélvelas antes del primer borrador; registra Puntos
abiertos solo con el aplazamiento o borrador parcial acordado. Si aparecen nuevas dudas
en fases posteriores, resuélvelas antes de implementar la parte afectada. Los
desconocidos ajenos al cambio en module-contract.md no obligan a abrir un cuestionario
ni a bloquear esta preparación.
