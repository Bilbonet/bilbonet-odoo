---
id: change-2026-12-24-separar-historico-pos
title: "Separar el histórico POS en Odoo 18"
status: implementing
module: "l10n_es_ticketbai_oca_history"
created: 2026-12-24
---

## Cambio y límites

El histórico de TicketBAI y BATUZ/LROE funciona sin Punto de Venta. El complemento
`l10n_es_ticketbai_pos_oca_history` conserva y muestra el vínculo con pedidos POS
migrados cuando se necesita. Los módulos de origen de OCA no coexisten en Odoo 18; esta
versión no incorpora hooks de retirada de dichos módulos ni scripts de migración. Los
datos eliminados antes de la migración no se recuperan.

## Criterios de aceptación

- **CA1 — Histórico sin POS.** El histórico base depende de Contabilidad y permite
  consultar sus registros sin instalar Punto de Venta.
- **CA2 — Histórico con POS.** Con el complemento y Punto de Venta instalados, los
  registros muestran su pedido POS conservado con la misma identidad de campo.
- **CA3 — Migración.** Las relaciones existentes se conservan al migrar con el
  complemento y Punto de Venta instalados; se contrastan en una copia aislada.

## Impacto en Odoo

El complemento depende del histórico base y de `point_of_sale` y se instala
automáticamente cuando se cumplen las dependencias y está disponible. Conserva
`tbai.invoice.pos_order_id` y extiende la vista del histórico. En Odoo 16 debe
instalarse el complemento antes de retirar el addon POS de OCA o actualizar un histórico
anterior con vínculos POS. La transferencia de metadatos y el orden de actualización
requieren validación real; la inspección estática no acredita que se conserven los
datos. No se ejecutan migraciones ni operaciones de base de datos.

## Pruebas manuales y aprobación

- **M1 — Histórico sin POS.** Instalar el histórico base sin Punto de Venta y consultar
  registros y archivos → Punto de Venta no se instala y el histórico es accesible.
  Comprueba: CA1.
  - [ ] Realizada correctamente
  - [ ] No se realiza ahora
- **M2 — Histórico con POS.** Migrar una copia con vínculos POS, instalar ambos
  históricos y consultar registros → se conservan los pedidos y archivos relacionados.
  Comprobar también la actualización de una instalación previa del histórico de Odoo 18.
  Comprueba: CA2 y CA3.
  - [ ] Realizada correctamente
  - [ ] No se realiza ahora

**Conformidad del usuario:** pendiente.

## Pruebas automatizadas

**Decisión:** no solicitadas. **Resultado:** no ejecutadas. El pre-commit solicitado
comprueba calidad estática, no la conservación de datos ni el funcionamiento en Odoo.
