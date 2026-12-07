# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests.common import TransactionCase

from ..hooks import HISTORY_CLASSES, MODULE


class TestHistoryOwnership(TransactionCase):
    def test_preserved_models_and_fields_have_history_owners(self):
        data = self.env["ir.model.data"]
        for cls in HISTORY_CLASSES:
            model = self.env["ir.model"]._get(cls._name)
            self.assertTrue(model, cls._name)
            self.assertTrue(
                data.search_count(
                    [
                        ("module", "=", MODULE),
                        ("model", "=", "ir.model"),
                        ("res_id", "=", model.id),
                    ]
                ),
                cls._name,
            )
            names = {field.name for field in cls._field_definitions}
            for field in model.field_id.filtered(
                lambda f, names=names: f.name in names
            ):
                self.assertTrue(
                    data.search_count(
                        [
                            ("module", "=", MODULE),
                            ("model", "=", "ir.model.fields"),
                            ("res_id", "=", field.id),
                        ]
                    ),
                    f"{cls._name}.{field.name}",
                )

    def test_invoice_operation_relation_has_history_owner(self):
        self.assertTrue(
            self.env["ir.model.relation"].search_count(
                [
                    ("module.name", "=", MODULE),
                    ("name", "=", "account_invoice_lroe_operation_rel"),
                ]
            )
        )

    def test_selection_values_have_history_owners(self):
        data = self.env["ir.model.data"]
        owned_field_ids = data.search(
            [("module", "=", MODULE), ("model", "=", "ir.model.fields")]
        ).mapped("res_id")
        fields = self.env["ir.model.fields"].search(
            [("id", "in", owned_field_ids), ("ttype", "=", "selection")]
        )
        selections = self.env["ir.model.fields.selection"].search(
            [("field_id", "in", fields.ids)]
        )
        for selection in selections:
            self.assertTrue(
                data.search_count(
                    [
                        ("module", "=", MODULE),
                        ("model", "=", "ir.model.fields.selection"),
                        ("res_id", "=", selection.id),
                    ]
                ),
                f"{selection.field_id.model}.{selection.field_id.name}={selection.value}",
            )
