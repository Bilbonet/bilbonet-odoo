# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    used_address_picking = fields.Boolean(
        string="Used like mail for picking",
    )
    mail_addresses_picking = fields.One2many(
        comodel_name="res.partner",
        inverse_name="parent_id",
        string="Mails for pickings",
        domain=[("used_address_picking", "=", True)],
    )

    def get_picking_mail_recipients(self):
        """Return picking recipients on this contact and its parent level."""
        if not self:
            return self
        self.ensure_one()
        recipients = self.mail_addresses_picking | self.parent_id.mail_addresses_picking
        if self.used_address_picking:
            recipients |= self
        return recipients
