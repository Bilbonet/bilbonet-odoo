# TicketBAI POS OCA History

This Odoo 18 addon retains the link between historical TicketBAI invoices and point of
sale orders. It extends `l10n_es_ticketbai_oca_history` and requires `point_of_sale`,
but does not depend on or coexist with the original TicketBAI POS addon.

## Retention constraints

- In Odoo 16, install the POS history addon before removing the source TicketBAI POS
  addon or upgrading an earlier history installation containing POS links.
- Preserve the original `tbai.invoice.pos_order_id` field identity and keep Point of
  Sale installed while its order links are needed.
- Verify migration and representative links on an isolated database and filestore.
  Follow workspace authorization rules before database operations.
