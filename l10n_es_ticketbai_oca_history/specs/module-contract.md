# Contrato del módulo

## Propósito y límites

Conservar para consulta registros esenciales de TicketBAI y BATUZ/LROE tras la retirada
de los addons originales de OCA. Los registros permanecen en sus modelos y tablas
originales. El módulo no conserva todos los campos operativos ni ofrece los flujos
originales de envío.

## Acceso y consulta

Las vistas de histórico permiten consultar facturas TicketBAI, operaciones LROE,
respuestas, relaciones y archivos disponibles. Los registros con compañía están sujetos
a reglas de compañía. La navegación está bajo la configuración de Contabilidad y los
permisos de lectura se conceden al grupo de usuarios contables.

## Restricciones de datos y actualización

El módulo depende de `account`. El complemento `l10n_es_ticketbai_pos_oca_history`
requiere el módulo principal y `point_of_sale`, y conserva el vínculo con los pedidos de
POS cuando se necesita. Los módulos de histórico necesarios deben instalarse antes de
retirar los módulos originales; una instalación posterior no recupera los datos
eliminados. La reinstalación de los addons originales con este módulo instalado no está
soportada. Desinstalar el histórico puede eliminar los datos conservados.

La conservación utiliza metadatos de modelos, campos y valores de selección, la relación
entre facturas y operaciones y adjuntos binarios. La transición debe comprobarse con una
copia aislada de la base de datos y su filestore antes de aplicarla en producción.

## Riesgos y áreas sensibles

La coexistencia con los addons originales depende de la construcción del registro de
Odoo. La conservación efectiva de registros, relaciones, estados y adjuntos requiere
comprobación funcional; la lectura del código no acredita su resultado.
