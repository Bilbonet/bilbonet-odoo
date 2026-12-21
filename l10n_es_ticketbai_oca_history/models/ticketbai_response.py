# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models


class TicketBAIResponse(models.Model):
    _name = "tbai.response"
    _description = "Historical TicketBAI response"
    tbai_invoice_id = fields.Many2one("tbai.invoice", ondelete="cascade")
    xml = fields.Binary(attachment=True)
    xml_fname = fields.Char()
    state = fields.Selection(
        [
            ("00", "Received"),
            ("01", "Rejected"),
            ("-1", "Request error"),
            ("-2", "Build error"),
        ]
    )
    tbai_response_message_ids = fields.One2many(
        "tbai.response.message", "tbai_response_id"
    )


class TicketBAIResponseMessage(models.Model):
    _name = "tbai.response.message"
    _description = "Historical TicketBAI response message"
    tbai_response_id = fields.Many2one("tbai.response", ondelete="cascade")
    code = fields.Char()
    description = fields.Char(translate=True)
