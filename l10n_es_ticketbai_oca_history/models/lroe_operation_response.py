# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import fields, models

from .history_mixin import HistoricalModel


class LROEOperationResponse(models.Model):
    _name = "lroe.operation.response"
    _description = "Historical LROE response"
    _history_source = "l10n_es_ticketbai_api_batuz"
    _build_model = HistoricalModel.__dict__["_build_model"]
    lroe_operation_id = fields.Many2one("lroe.operation", ondelete="cascade")
    response_line_ids = fields.One2many(
        "lroe.operation.response.line", "lroe_response_id"
    )
    xml = fields.Binary(attachment=True)
    xml_fname = fields.Char()
    state = fields.Selection(
        [
            ("-2", "Build error"),
            ("-1", "Request error"),
            ("Correcto", "Correct"),
            ("ParcialmenteCorrecto", "Partially correct"),
            ("Incorrecto", "Incorrect"),
        ]
    )
    code = fields.Char()
    description = fields.Char()
    lroe_record_id = fields.Char()
    lroe_record_number = fields.Char()
    lroe_record_date = fields.Char()


class LROEOperationResponseLine(models.Model):
    _name = "lroe.operation.response.line"
    _description = "Historical LROE response line"
    _history_source = "l10n_es_ticketbai_api_batuz"
    _build_model = HistoricalModel.__dict__["_build_model"]
    lroe_response_id = fields.Many2one("lroe.operation.response", ondelete="cascade")
    tbai_response_id = fields.Many2one("tbai.response", ondelete="cascade")
    state = fields.Selection(
        [
            ("Correcto", "Correct"),
            ("AceptadoConErrores", "Accepted with errors"),
            ("Incorrecto", "Incorrect"),
        ]
    )
    code = fields.Char()
    description = fields.Char()
