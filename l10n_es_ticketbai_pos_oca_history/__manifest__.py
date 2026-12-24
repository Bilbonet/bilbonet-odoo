# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "TicketBAI POS OCA History",
    "summary": "Preserve point of sale links in TicketBAI history",
    "version": "16.0.1.0.0",
    "development_status": "Alpha",
    "category": "Accounting/Localizations",
    "website": "https://github.com/bilbonet/bilbonet-odoo",
    "author": "Jesus Ramiro (Bilbonet)",
    "maintainers": ["bilbonet"],
    "license": "AGPL-3",
    "depends": ["l10n_es_ticketbai_oca_history", "point_of_sale"],
    "data": ["views/ticketbai_invoice_views.xml"],
    "auto_install": True,
    "post_init_hook": "post_init_hook",
}
