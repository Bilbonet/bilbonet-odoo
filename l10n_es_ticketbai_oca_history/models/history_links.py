# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    def action_open_from_lroe_history(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "res_model": "account.move",
            "res_id": self.id,
            "views": [(False, "form")],
            "target": "current",
        }


class TicketBAIInvoiceLinks(models.Model):
    _inherit = "tbai.invoice"

    invoice_id = fields.Many2one("account.move")
    cancelled_invoice_id = fields.Many2one("account.move")
    lroe_operation_id = fields.Many2one("lroe.operation")


class LROEOperationLinks(models.Model):
    _inherit = "lroe.operation"

    invoice_ids = fields.Many2many(
        "account.move",
        "account_invoice_lroe_operation_rel",
        "lroe_operation_id",
        "invoice_id",
    )
