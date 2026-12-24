# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from lxml import etree

from odoo.tests.common import TransactionCase


class TestPosHistory(TransactionCase):
    def test_pos_order_field_and_history_view(self):
        field = self.env["tbai.invoice"]._fields["pos_order_id"]
        self.assertEqual(field.comodel_name, "pos.order")
        view = self.env["tbai.invoice"].get_view(view_type="form")
        arch = etree.fromstring(view["arch"])
        self.assertEqual(len(arch.xpath("//field[@name='pos_order_id']")), 1)
