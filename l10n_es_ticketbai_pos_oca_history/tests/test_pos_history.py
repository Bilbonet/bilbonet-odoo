# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests.common import TransactionCase


class TestPosHistory(TransactionCase):
    def test_pos_order_field_is_owned_by_history_addon(self):
        field = self.env["ir.model.fields"].search(
            [("model", "=", "tbai.invoice"), ("name", "=", "pos_order_id")]
        )
        self.assertEqual(len(field), 1)
        self.assertEqual(field.relation, "pos.order")
        owner = self.env.ref(
            "l10n_es_ticketbai_pos_oca_history."
            "retained_field_tbai_invoice__pos_order_id"
        )
        self.assertEqual(owner, field)
        self.assertTrue(
            self.env["ir.model.data"].search_count(
                [
                    ("module", "=", "l10n_es_ticketbai_pos_oca_history"),
                    ("name", "=", "retained_field_tbai_invoice__pos_order_id"),
                    ("noupdate", "=", True),
                ]
            )
        )
