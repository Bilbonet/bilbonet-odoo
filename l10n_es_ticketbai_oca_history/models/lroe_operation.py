# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models

from .history_mixin import HistoricalModel


class LROEChapter(models.Model):
    _name = "lroe.chapter"
    _description = "Historical LROE chapter"
    _history_source = "l10n_es_ticketbai_api_batuz"
    _build_model = HistoricalModel.__dict__["_build_model"]
    name = fields.Char()
    code = fields.Char()
    model = fields.Selection([("240", "LROE PJ 240"), ("140", "LROE PF 140")])
    lroe_chapter_id = fields.Many2one("lroe.chapter")


class LROEOperation(models.Model):
    _name = "lroe.operation"
    _description = "Historical LROE operation"
    _history_source = "l10n_es_ticketbai_api_batuz"
    _build_model = HistoricalModel.__dict__["_build_model"]
    _order = "id desc"
    name = fields.Char()
    company_id = fields.Many2one("res.company")
    type = fields.Selection(
        [("A00", "Create"), ("AN0", "Cancel"), ("M00", "Update"), ("C00", "Query")]
    )
    state = fields.Selection(
        [
            (x, x.replace("_", " ").title())
            for x in ("draft", "error", "cancel", "recorded_warning", "recorded")
        ]
    )
    lroe_chapter_id = fields.Many2one("lroe.chapter")
    lroe_subchapter_id = fields.Many2one("lroe.chapter")
    tbai_invoice_ids = fields.One2many("tbai.invoice", "lroe_operation_id")
    invoice_ids = fields.Many2many(
        "account.move",
        "account_invoice_lroe_operation_rel",
        "lroe_operation_id",
        "invoice_id",
    )
    xml_datas = fields.Binary(attachment=True)
    xml_datas_fname = fields.Char()
    trx_gzip_file = fields.Binary(attachment=True)
    trx_gzip_fname = fields.Char()
    response_ids = fields.One2many("lroe.operation.response", "lroe_operation_id")
