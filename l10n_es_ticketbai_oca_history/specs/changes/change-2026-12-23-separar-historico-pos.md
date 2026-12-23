---
id: change-2026-12-23-separar-historico-pos
title: "Separar el histórico de pedidos POS"
status: verified
module: "l10n_es_ticketbai_oca_history"
created: 2026-12-23
---

# Separar el histórico de pedidos POS

## Cambio y límites

Aplicar en Odoo 16 la separación acordada para Odoo 15. El histórico principal conserva
TicketBAI y BATUZ/LROE sin instalar Punto de Venta. Un complemento opcional conserva la
relación entre los registros TicketBAI y los pedidos POS. Ambos históricos son de
consulta y no recuperan datos ya eliminados ni sustituyen los procesos de envío.

## Criterios de aceptación

- **CA1 — Histórico sin POS:** instalar el histórico principal sin Punto de Venta no lo
  instala y permite consultar los registros y archivos conservados de TicketBAI y,
  cuando existan, BATUZ/LROE.
- **CA2 — Histórico con POS:** con el complemento y Punto de Venta instalados, los
  registros TicketBAI conservan y muestran su pedido POS tras retirar los addons OCA.
- **CA3 — Actualización:** en una instalación que ya conserva vínculos POS, instalar el
  complemento antes de actualizar el histórico principal mantiene esos vínculos.

## Impacto en Odoo

El histórico principal depende de `account`; el complemento
`l10n_es_ticketbai_pos_oca_history` depende del histórico y de `point_of_sale`. Su
instalación automática requiere que ambos estén disponibles y se cumplan las reglas de
instalación automática de Odoo; en instalaciones existentes se instala expresamente. El
complemento registra la propiedad del campo original antes de retirar el addon POS de
OCA y hereda la vista histórica. Debe mantenerse instalado Punto de Venta para conservar
la relación. Los modelos, reglas de acceso, adjuntos y registros de BATUZ/LROE conservan
su alcance anterior.

La firma del hook y el mecanismo de propiedad de metadatos se han contrastado con el
código local de Odoo 16. La conservación durante instalación, retirada y recarga debe
comprobarse con una copia aislada de la base de datos y su filestore; la lectura del
código no demuestra el resultado. No se autoriza una migración de base de datos.

## Pruebas manuales y aprobación

Marca como máximo una casilla por prueba. Las pruebas M comprueban los criterios CA.

- **M1 — Instalación sin POS.** Instalar el histórico principal en una copia sin Punto
  de Venta, retirar los addons originales y consultar los registros y archivos
  disponibles → Punto de Venta no se instala y el histórico sigue accesible. Comprueba:
  CA1.
  - [x] Realizada correctamente
  - [ ] No se realiza ahora
- **M2 — Pedidos POS.** Instalar ambos históricos con datos POS, retirar los addons OCA,
  recargar el registro y consultar los registros → se conservan los pedidos relacionados
  y los archivos y respuestas disponibles. Comprueba: CA2.
  - [x] Realizada correctamente
  - [ ] No se realiza ahora
- **M3 — Instalación existente.** Instalar el complemento antes de actualizar una
  versión anterior del histórico principal con vínculos POS → los vínculos siguen
  accesibles tras la actualización. Comprueba: CA3.
  - [x] Realizada correctamente
  - [ ] No se realiza ahora
- **M4 — BATUZ/LROE.** Repetir la transición con registros BATUZ/LROE → las operaciones,
  relaciones, respuestas y archivos existentes siguen accesibles. Comprueba: CA1.
  - [x] Realizada correctamente
  - [ ] No se realiza ahora

**Conformidad del usuario:** las pruebas funcionales se han realizado correctamente,
según confirmación del usuario.

## Pruebas automatizadas

**Decisión:** no solicitadas; no se ejecutan por defecto. **Resultado:** no ejecutadas.

Comprobaciones estáticas realizadas: sintaxis Python y XML, manifiestos, dependencias,
referencia de la vista heredada e icono. No verifican la conservación en una base real.

La puerta del repositorio
`pre-commit run --all-files --show-diff-on-failure --color=always` se ejecutó
correctamente.

## Ajustes pendientes
