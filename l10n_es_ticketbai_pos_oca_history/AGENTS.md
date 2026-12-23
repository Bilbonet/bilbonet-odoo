# TicketBAI POS OCA History

This Odoo 15 addon retains the link between historical TicketBAI invoices and point of
sale orders. It extends `l10n_es_ticketbai_oca_history` and requires `point_of_sale`,
but does not depend on the original TicketBAI POS addon.

## Retention constraints

- Install this addon before removing the source TicketBAI POS addon. For an existing
  history installation, install it before upgrading the base history addon. Keep Point
  of Sale installed while its order links are needed.
- The installation hook gives this addon ownership of the original field metadata.
  Preserve that ownership and field identity across changes.
- Validate coexistence with the source addon, removal and registry reload on an isolated
  database, and compare representative order links. Follow workspace authorization rules
  before database operations.
