# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo.tests.common import TransactionCase


class TestHistorySecurity(TransactionCase):
    def test_accounting_access_is_read_only(self):
        models = (
            "tbai.invoice",
            "tbai.invoice.customer",
            "tbai.response",
            "tbai.response.message",
            "lroe.chapter",
            "lroe.operation",
            "lroe.operation.response",
            "lroe.operation.response.line",
        )
        group = self.env.ref("account.group_account_user")
        for model in models:
            access = self.env.ref(
                "l10n_es_ticketbai_oca_history.access_" + model.replace(".", "_")
            )
            self.assertEqual(access.model_id.model, model)
            self.assertEqual(access.group_id, group)
            self.assertTrue(access.perm_read)
            self.assertFalse(
                access.perm_write or access.perm_create or access.perm_unlink
            )

    def test_company_rules_are_global(self):
        models = (
            "tbai.invoice",
            "tbai.invoice.customer",
            "tbai.response",
            "tbai.response.message",
            "lroe.operation",
            "lroe.operation.response",
            "lroe.operation.response.line",
        )
        for model in models:
            rule = self.env.ref(
                "l10n_es_ticketbai_oca_history.rule_" + model.replace(".", "_")
            )
            self.assertEqual(rule.model_id.model, model)
            self.assertFalse(rule.groups)
            self.assertIn("company_ids", rule.domain_force)
