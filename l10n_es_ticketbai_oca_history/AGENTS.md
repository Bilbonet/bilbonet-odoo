# TicketBAI OCA History

This Odoo 15 addon retains essential TicketBAI and BATUZ/LROE records for consultation
after the original OCA TicketBAI addons are uninstalled. It uses the original models and
tables and does not provide submission workflows.

## Data retention boundaries

- Install History before removing the source addons. Removing History can remove the
  retained models and records.
- `hooks.py` claims ownership of selected model and field metadata, selection values,
  LROE chapters, and the invoice-operation relation. Preserve this ownership and model
  registration order when changing the historical schema.
- POS order links are retained by `l10n_es_ticketbai_pos_oca_history`; coordinate
  ownership and installation order with that addon when changing the historical schema.
- Binary XML fields use attachments. Keep their original model, record, and field
  identities when changing retained data or access.
- `models/history_mixin.py` uses Odoo 15 registry internals to coexist with the source
  addons and define historical models after their removal. Reinstalling source addons
  while History is installed is unsupported.
- History views are under Accounting configuration; the parent menu restricts navigation
  to accounting managers. Record rules restrict records by company.

## Validation

After changing retention or registry behavior, verify installation before source addon
removal, uninstallation and registry reload on an isolated database, and compare
representative records, relations, statuses, and attachments. Follow workspace
authorization rules before database operations.
