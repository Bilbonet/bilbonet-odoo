# Contrato del módulo

Este documento recoge hechos estables observados en el módulo y su documentación.
No constituye una aprobación funcional ni evidencia de ejecución.

## Propósito y alcance

`l10n_es_ticketbai_oca_history` conserva información esencial de facturas
TicketBAI y operaciones BATUZ/LROE para su consulta después de desinstalar los
módulos originales de TicketBAI de OCA. Los registros permanecen en sus modelos
y tablas originales; no se copian a nuevos modelos históricos.

Las vistas de histórico son de consulta. El módulo no proporciona los flujos
originales de envío ni conserva todos los campos y modelos operativos originales.

## Datos y relaciones principales

El histórico incluye identificadores, destinatarios, estados, errores, vínculos
con facturas contables y archivos XML y respuestas disponibles. Las operaciones
LROE conservan vínculos con facturas contables, capítulos, estados, archivos y
respuestas. El módulo complementario `l10n_es_ticketbai_pos_oca_history`
conserva los vínculos con pedidos del punto de venta.

## Acceso y navegación

Las vistas se encuentran en la configuración de Contabilidad, bajo TicketBAI,
con entradas para facturas TicketBAI y operaciones BATUZ/LROE. La navegación
está restringida por el menú padre a responsables de contabilidad y las reglas
de registro limitan los datos por compañía.

## Dependencias y restricciones de conservación

- El módulo corresponde a Odoo 15 y depende de `account`; los módulos originales
  de TicketBAI no son dependencias permanentes.
- Debe instalarse antes de desinstalar los módulos originales: una instalación
  posterior no recupera registros o archivos ya eliminados.
- Desinstalar este módulo puede eliminar los modelos y registros conservados.
  La reinstalación de los módulos originales mientras este está instalado no
  está soportada.
- Para conservar vínculos con pedidos de punto de venta se requiere el módulo
  complementario y mantener instalado Point of Sale. Debe coordinarse su
  instalación con la transición o actualización del histórico.
- Los campos binarios XML usan adjuntos: sus identidades de modelo, registro y
  campo son relevantes para conservar el acceso a los archivos.

## Áreas sensibles

La titularidad de metadatos y relaciones y el orden de registro de modelos son
relevantes para la conservación. `models/history_mixin.py` utiliza internals
del registro de Odoo 15 para coexistir con los módulos originales y definir los
modelos históricos tras su retirada. Los cambios en estas áreas requieren
revisar también el módulo complementario de punto de venta.
