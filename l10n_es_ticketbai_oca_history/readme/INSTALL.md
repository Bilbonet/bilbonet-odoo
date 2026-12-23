Install this module **before** uninstalling the original TicketBAI modules.
Installing it after the original modules have already been removed cannot
recover records or files that were deleted during their uninstallation.

The module depends on Accounting. To retain point of sale order links, install
TicketBAI POS OCA History while Point of Sale is installed and before uninstalling
the original TicketBAI POS module. It is automatically selected for installation
when this module is installed with Point of Sale already installed, provided that
the addon is available and the apps list is up to date.

For databases already using an earlier version of this history module with point
of sale history, install TicketBAI POS OCA History before upgrading this module.
Check that the complementary module is installed even if the original TicketBAI
modules have already been removed. Keep Point of Sale installed to retain the
order links.

The original TicketBAI modules are not permanent dependencies of the history
modules.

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
