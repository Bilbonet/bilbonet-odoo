This module provides consultation of essential TicketBAI invoices and BATUZ/LROE
operations retained before the original OCA TicketBAI modules were uninstalled
in Odoo 16 and subsequently migrated to Odoo 18. Existing records remain in
their original models and tables; they are not copied to new historical models.

The history includes invoice identifiers, recipients, statuses, error messages,
links to accounting invoices, and available XML files and responses. The optional
TicketBAI POS OCA History module retains links to point of sale orders. BATUZ/LROE
operations retain their links to accounting invoices, chapters, statuses, and
available files and responses.

The LROE history brings related invoices, submission responses, and available
files together so users can consult the records after the sending modules have
been removed.

The module provides read-only history views. It does not provide the original
TicketBAI or BATUZ submission workflows, and it does not preserve every
operational field or model from the original modules.
