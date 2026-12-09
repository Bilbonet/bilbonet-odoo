# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "TicketBAI and BATUZ History",
    "summary": "Preserve TicketBAI and BATUZ records for consultation",
    "version": "15.0.1.0.0",
    "development_status": "Alpha",
    "category": "Accounting/Localizations",
    "website": "https://github.com/Bilbonet/bilbonet-odoo",
    "author": "Jesus Ramiro (Bilbonet), Bilbonet",
    "maintainers": ["bilbonet"],
    "license": "AGPL-3",
    "depends": ["account", "point_of_sale"],
    "data": [
        "views/ticketbai_invoice_views.xml",
        "views/lroe_operation_views.xml",
        "views/menu_views.xml",
    ],
    "post_init_hook": "post_init_hook",
}
