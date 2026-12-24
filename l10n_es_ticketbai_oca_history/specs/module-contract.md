# Contrato del módulo

## Propósito y límites

En Odoo 18, conservar para consulta registros esenciales de TicketBAI y BATUZ/LROE tras
la retirada de los addons originales de OCA. Los registros permanecen en sus modelos y
tablas originales. El módulo no conserva todos los campos operativos ni ofrece los
flujos originales de envío.

## Acceso y consulta

Las vistas de histórico permiten consultar facturas TicketBAI, operaciones LROE,
respuestas, relaciones y archivos disponibles. Los registros con compañía están sujetos
a reglas de compañía. La navegación está bajo la configuración de Contabilidad y los
permisos de lectura se conceden al grupo de usuarios contables.

## Restricciones de datos y actualización

El módulo depende de `account`. El complemento opcional
`l10n_es_ticketbai_pos_oca_history` requiere `point_of_sale` y conserva los vínculos con
pedidos POS. En Odoo 16 debe instalarse el histórico antes de retirar los módulos
originales; una instalación posterior no recupera los datos eliminados. La versión 18
conserva los modelos históricos sin contemplar coexistencia con los addons originales.
Desinstalar el histórico puede eliminar los datos conservados.

La conservación utiliza metadatos de modelos, campos y valores de selección, la relación
entre facturas y operaciones y adjuntos binarios. La transición debe comprobarse con una
copia aislada de la base de datos y su filestore antes de aplicarla en producción.

## Riesgos y áreas sensibles

La conservación efectiva durante la migración de registros, relaciones, estados,
permisos y adjuntos requiere comprobación funcional; la lectura del código no acredita
su resultado.
