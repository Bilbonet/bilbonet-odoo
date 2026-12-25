---
id: change-YYYY-MM-DD-short-slug
title: "<Título de la funcionalidad>"
status: draft
module: "<nombre técnico del módulo>"
created: YYYY-MM-DD
---

# Especificación del cambio

<!-- Describe el acuerdo vigente. Si cambia una decisión, reescribe las partes
afectadas y elimina contradicciones y propuestas descartadas. No transcribas
respuestas ni añadas bitácoras o historiales fechados. Conserva los metadatos
mínimos y la evidencia útil; limita antecedentes necesarios a notas breves.
Consulta Especificación vigente en ../README.md. -->

<!-- Usa este núcleo para cambios acotados. Amplía la misma spec según el
riesgo y la incertidumbre siguiendo ../README.md; no rellenes secciones
opcionales con «No aplica» ni uses la plantilla como cuestionario. -->

<!-- Aplica Análisis del ecosistema Odoo del README a los flujos y mecanismos
relacionados con el cambio, y contrasta la propuesta con casos relevantes.
Incorpora solo los hallazgos útiles en los apartados existentes; no añadas
un inventario, cuestionario o documento de análisis obligatorio. -->

<!-- Antes del primer borrador, plantea las decisiones relevantes que falten,
sus consecuencias y opciones; incorpora las respuestas al acuerdo. Deja puntos
abiertos solo si el usuario acuerda aplazarlos o pide un borrador parcial.
En ese caso, explica los puntos antes de Criterios de aceptación y delimita
el alcance pendiente; no uses recomendaciones sin decidir como requisitos.
Si el cambio ya está completamente definido, no fabriques preguntas. -->

## Cambio y límites

<!-- Explica brevemente la necesidad y el comportamiento esperado, incluidos
los límites que eviten ambigüedades. Aprovecha la petición y el contexto ya
conocidos, sin duplicarlos en apartados separados. -->

## Criterios de aceptación

- **CA1 — <Título breve>:** <Resultado que debe cumplirse>.

<!-- El usuario conoce la aplicación y el cambio. Expresa cada criterio en una
o dos frases claras; lleva el detalle de implementación a su sección técnica.
Añade los criterios necesarios, sin un número fijo. Usa Dado/Cuando/Entonces
solo cuando aclare el caso; no repitas el requisito en dos formatos. -->

## Impacto en Odoo

<!-- Parte de la solución más sencilla que cumpla el acuerdo y reutiliza los
mecanismos existentes de la versión activa de Odoo y del módulo. Recoge los
efectos relevantes comprobados sobre flujos relacionados, dependencias y
extensiones, y los límites del contexto que no se haya podido comprobar. Explica el
mecanismo elegido y sus límites relevantes. Si un escenario exige piezas extra
o complejidad relevante, consulta primero su cobertura y coste de desarrollo,
mantenimiento y comprobación; incorpora solo lo acordado. Distingue ampliaciones
opcionales de garantías necesarias de seguridad e integridad. Consulta
Solución más sencilla y ampliaciones de alcance en ../README.md. -->

<!-- Resume las áreas afectadas y las restricciones relevantes verificadas.
Desglosa solo lo necesario: modelos/campos, vistas/acciones, seguridad y
multicompañía, datos, instalación/actualización/migraciones o integraciones.
No supongas ausencia de impacto porque el cambio tenga pocas líneas. -->

## Pruebas manuales y aprobación

Marca como máximo una casilla por prueba. Usa **Realizada correctamente** si
obtienes el resultado esperado, o **No se realiza ahora** si decides aplazarla.
El motivo es opcional. Deja ambas vacías si está pendiente o falla, y comunica
los fallos por chat o en Ajustes pendientes. Da tu conformidad cuando termines.

Los CA indican qué debe cumplirse. Las pruebas M comprueban esos criterios.

- **M1 — <Título que indica qué se comprueba>.** <Qué hacer> → <Qué debe ocurrir>. Comprueba: CA1.
    - [ ] Realizada correctamente
    - [ ] No se realiza ahora

**Conformidad del usuario:** pendiente.

<!-- Un caso por prueba, con título significativo, acción, resultado esperado y
criterios cubiertos. Enumera cada referencia completa. Usa el plan técnico para
comprobaciones internas. Aplica Pruebas manuales y aprobación de ../README.md
para registrar la decisión por chat o en la spec y determinar el cierre. Si se
aplaza una prueba, indica su alcance sin atribuirle un resultado. Conserva las
observaciones útiles y la conformidad explícita ya registrada. -->

## Pruebas automatizadas

**Decisión:** no solicitadas; no se ejecutan por defecto.
**Resultado:** no ejecutadas.

<!-- Ejecuta pruebas automatizadas solo con autorización explícita aplicable.
Si se solicitan, registra aquí cuáles, su resultado y evidencia; mientras estén
pendientes o fallen, mantén implementing. Aplica las condiciones de cierre de
Pruebas manuales y aprobación en ../README.md e indica cualquier cobertura que
quede sin comprobar por aplazamiento. Conserva aquí también
otras comprobaciones técnicas realmente realizadas y su evidencia, si existen.
Completar estos apartados no autoriza operaciones de base de datos. -->

<!-- Añade secciones solo cuando sean útiles: Actores y permisos, Escenarios
funcionales, Riesgos o una referencia a decisions/. Los puntos abiertos acordados
se explican antes de los criterios. Conserva el detalle técnico necesario y los
límites de lo comprobado sin trasladarlos a cada prueba manual. -->

<!-- Al cerrar, aplica Revisión final de especificación e implementación del
README sobre cobertura, corrección y coherencia. Informa de hallazgos y límites
sin añadir otro apartado obligatorio ni equiparar lectura de código con pruebas
superadas. Respeta las reglas existentes de verified y de conformidad. -->

## Ajustes pendientes

<!-- Espacio libre para notas o dictados del usuario durante la implementación
y las pruebas. No requiere buena redacción, identificadores ni campos fijos.
Al pedir revisar estos ajustes, la IA debe interpretarlos y contrastarlos con
la especificación y el código pertinente, aclarando solo dudas relevantes.
Debe incorporar cada punto a los requisitos, criterios, escenarios, Puntos
abiertos o los apartados de pruebas, según corresponda, y retirarlo de esta bandeja una
vez trasladado fielmente. Trasladar una nota no implica aprobarla, implementarla
ni verificarla: su situación debe quedar explícita en el apartado de destino.
Para notas que solo describan ajustes menores ya realizados y mantengan el acuerdo,
aplica la regla de ajustes menores de ../README.md: informa de su resolución al
retirarlas, sin convertirlas en requisitos ni en un historial de iteraciones.
Conserva aquí únicamente las notas aún no procesadas. Consulta ../README.md. -->
