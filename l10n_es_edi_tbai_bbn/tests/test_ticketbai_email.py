# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from odoo.addons.l10n_es_edi_tbai.tests.common import TestEsEdiTbaiCommon


class TestTicketbaiEmail(TestEsEdiTbaiCommon):
    def setUp(self):
        super().setUp()
        self.invoice = self.create_invoice(invoice_line_ids=[{}])
        self.sender = self.env["account.move.send"]
        self.xml = self.env["ir.attachment"].create(
            {
                "name": "ticketbai_post.xml",
                "raw": b"ticketbai",
                "mimetype": "application/xml",
            }
        )
        self.other_xml = self.env["ir.attachment"].create(
            {"name": "other.xml", "raw": b"other", "mimetype": "application/xml"}
        )

    def _link_ticketbai_xml(self):
        document = self.env["l10n_es_edi_tbai.document"].create(
            {
                "name": "TicketBAI",
                "date": self.invoice.invoice_date,
                "company_id": self.invoice.company_id.id,
                "xml_attachment_id": self.xml.id,
            }
        )
        self.invoice.l10n_es_tbai_post_document_id = document

    def _widget(self):
        return self.sender.with_context(
            sending_method={"email"}
        )._get_default_mail_attachments_widget(
            self.invoice, self.env["mail.template"], extra_edis={"es_tbai"}
        )

    def _mail_attachments(self, widget=None):
        params = self.sender._get_mail_params(
            self.invoice,
            {
                "mail_attachments_widget": widget or [],
                "author_partner_id": self.env.user.partner_id.id,
                "mail_body": "",
                "mail_subject": "Invoice",
                "mail_partner_ids": self.partner_a.ids,
            },
        )
        return dict(params["attachments"])

    def test_placeholder_respects_preference(self):
        placeholder = f"placeholder_{self.invoice._l10n_es_tbai_get_attachment_name()}"
        self.assertNotIn(placeholder, [item["id"] for item in self._widget()])
        self.partner_a.tbai_send_xml = True
        self.assertIn(placeholder, [item["id"] for item in self._widget()])

    def test_existing_and_newly_generated_xml(self):
        widget = self._widget()
        self._link_ticketbai_xml()
        self.assertNotIn(self.xml.id, [item["id"] for item in self._widget()])
        self.assertNotIn(self.xml.name, self._mail_attachments(widget))
        self.partner_a.tbai_send_xml = True
        self.assertIn(self.xml.id, [item["id"] for item in self._widget()])
        self.assertIn(self.xml.name, self._mail_attachments(widget))

    def test_other_and_manual_attachments_are_preserved(self):
        self._link_ticketbai_xml()
        widget = [
            {"id": self.other_xml.id, "name": self.other_xml.name, "manual": True},
            {"id": self.xml.id, "name": self.xml.name, "manual": True},
        ]
        attachments = self._mail_attachments(widget)
        self.assertIn(self.xml.name, attachments)
        self.assertIn(self.other_xml.name, attachments)
        self.assertIn(
            self.xml, self.sender._get_invoice_extra_attachments(self.invoice)
        )

    def test_preference_changed_after_wizard_opens(self):
        self._link_ticketbai_xml()
        self.partner_a.tbai_send_xml = True
        widget = self._widget()
        self.assertIn(self.xml.id, [item["id"] for item in widget])
        self.partner_a.tbai_send_xml = False
        self.assertNotIn(self.xml.name, self._mail_attachments(widget))

    def test_commercial_partner_preference(self):
        contact = self.env["res.partner"].create(
            {"name": "Invoice contact", "parent_id": self.partner_a.id}
        )
        contact.tbai_send_xml = True
        self.assertTrue(self.partner_a.tbai_send_xml)
        self.assertTrue(contact.tbai_send_xml)

    def test_preference_is_company_dependent(self):
        other_company = self.env["res.company"].create({"name": "Other company"})
        self.partner_a.with_company(self.invoice.company_id).tbai_send_xml = True
        self.assertTrue(
            self.partner_a.with_company(self.invoice.company_id).tbai_send_xml
        )
        self.assertFalse(self.partner_a.with_company(other_company).tbai_send_xml)
