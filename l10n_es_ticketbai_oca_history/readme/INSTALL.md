In Odoo 16, install the history module before uninstalling the original
TicketBAI modules. Once records or files have been deleted, installing the
history module cannot recover them.

The module depends on Accounting. To retain point of sale order links, use
TicketBAI POS OCA History and keep Point of Sale installed. In Odoo 16, install
the POS history addon before removing the original TicketBAI POS addon or
upgrading an earlier history installation that contains these links. The original
TicketBAI modules are not dependencies of the Odoo 18 history modules.

Before migrating a database containing this history to Odoo 18:

1. Back up the database and its filestore.
2. Run the migration on a copy of the database with a corresponding copy of
   the filestore, following the migration procedure for each Odoo version.
3. Check that representative invoices, operations, responses, relations, and
   files are accessible in the history views.

This version targets Odoo 18 and does not provide coexistence with the original
OCA TicketBAI modules. The transition and retained data must be verified on an
isolated database before use in production.

Uninstalling this history module can remove the models and historical records
it retains. Keep the module installed for as long as that history is needed.
