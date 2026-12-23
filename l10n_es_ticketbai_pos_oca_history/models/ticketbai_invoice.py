# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models


class TicketBAIInvoice(models.Model):
    _inherit = "tbai.invoice"

    pos_order_id = fields.Many2one("pos.order")
