# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import SUPERUSER_ID, api


def post_init_hook(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})
    field = env["ir.model.fields"].search(
        [("model", "=", "tbai.invoice"), ("name", "=", "pos_order_id")]
    )
    field.ensure_one()
    env["ir.model.data"].create(
        {
            "module": "l10n_es_ticketbai_pos_oca_history",
            "name": "retained_field_tbai_invoice__pos_order_id",
            "model": "ir.model.fields",
            "res_id": field.id,
            "noupdate": True,
        }
    )
