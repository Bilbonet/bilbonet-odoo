# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models

from .history_mixin import HistoricalModel


class TicketBAICustomer(models.Model):
    _name = "tbai.invoice.customer"
    _description = "Historical TicketBAI recipient"
    _history_source = "l10n_es_ticketbai_api"
    _build_model = HistoricalModel.__dict__["_build_model"]

    tbai_invoice_id = fields.Many2one("tbai.invoice", ondelete="cascade")
    name = fields.Char()
    country_code = fields.Char()
    nif = fields.Char()
    identification_number = fields.Char()
    idtype = fields.Selection(
        [
            ("02", "VAT identification number"),
            ("03", "Passport"),
            ("04", "Official identification document"),
            ("05", "Residence certificate"),
            ("06", "Other document"),
        ]
    )
    address = fields.Char()
    zip = fields.Char()
