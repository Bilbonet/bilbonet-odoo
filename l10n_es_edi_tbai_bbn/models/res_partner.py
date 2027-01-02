# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    tbai_send_xml_store = fields.Boolean(company_dependent=True)
    tbai_send_xml = fields.Boolean(
        string="Attach TicketBAI XML to invoice emails",
        help="Automatically include the TicketBAI XML when emailing invoices. "
        "This does not affect reporting to the tax authority.",
        compute="_compute_tbai_send_xml",
        inverse="_inverse_tbai_send_xml",
    )

    @api.depends_context("company")
    @api.depends("commercial_partner_id", "commercial_partner_id.tbai_send_xml_store")
    def _compute_tbai_send_xml(self):
        for partner in self:
            partner.tbai_send_xml = partner.commercial_partner_id.tbai_send_xml_store

    def _inverse_tbai_send_xml(self):
        for partner in self:
            partner.commercial_partner_id.tbai_send_xml_store = partner.tbai_send_xml
