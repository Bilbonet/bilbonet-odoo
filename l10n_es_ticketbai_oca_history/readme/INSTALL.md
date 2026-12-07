Install this module **before** uninstalling the original TicketBAI modules.
Installing it after the original modules have already been removed cannot
recover records or files that were deleted during their uninstallation.

The module depends on Accounting and Point of Sale to retain references to
accounting invoices and point of sale orders. The original TicketBAI modules are
not permanent dependencies of the history module.

Before applying this transition to a production database:

1. Back up the database and its filestore.
2. Install this module on a copy of the database with a corresponding copy of
   the filestore, while the original TicketBAI modules are still installed.
3. Uninstall the original modules on the copy, review the uninstallation log,
   and check that representative invoices, operations, responses, and files are
   accessible in the history views.

Reinstalling the original TicketBAI modules while this module is installed is
not supported. This implementation targets Odoo 15 and requires separate review
for other major versions.

Uninstalling this history module can remove the models and historical records
it retains. Keep the module installed for as long as that history is needed.
