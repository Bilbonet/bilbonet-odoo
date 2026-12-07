# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models

from .history_mixin import HistoricalModel


class TicketBAIInvoice(models.Model):
    _name = "tbai.invoice"
    _description = "Historical TicketBAI invoice"
    _history_source = "l10n_es_ticketbai_api"
    _build_model = HistoricalModel.__dict__["_build_model"]
    _order = "id desc"

    name = fields.Char()
    company_id = fields.Many2one("res.company")
    previous_tbai_invoice_id = fields.Many2one("tbai.invoice")
    invoice_id = fields.Many2one("account.move")
    cancelled_invoice_id = fields.Many2one("account.move")
    pos_order_id = fields.Many2one("pos.order")
    lroe_operation_id = fields.Many2one("lroe.operation")
    signature_value = fields.Char()
    tbai_identifier = fields.Char()
    qr_url = fields.Char()
    qr = fields.Binary(attachment=True)
    datas = fields.Binary(attachment=True)
    datas_fname = fields.Char()
    file_size = fields.Integer()
    state = fields.Selection(
        [(x, x.title()) for x in ("draft", "pending", "sent", "cancel", "error")]
    )
    schema = fields.Selection(
        [("TicketBai", "Invoice"), ("AnulaTicketBai", "Cancellation")]
    )
    expedition_date = fields.Char()
    expedition_hour = fields.Char()
    operation_date = fields.Char()
    amount_total = fields.Char()
    number = fields.Char()
    number_prefix = fields.Char()
    tbai_response_ids = fields.One2many("tbai.response", "tbai_invoice_id")
    tbai_customer_ids = fields.One2many("tbai.invoice.customer", "tbai_invoice_id")
