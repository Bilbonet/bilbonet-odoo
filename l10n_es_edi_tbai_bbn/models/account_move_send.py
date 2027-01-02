# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from odoo import models


class AccountMoveSend(models.AbstractModel):
    _inherit = "account.move.send"

    def _tbai_exclude_from_email(self, move):
        partner = move.commercial_partner_id.with_company(move.company_id)
        return not partner.tbai_send_xml

    def _get_default_mail_attachments_widget(
        self,
        move,
        mail_template,
        invoice_edi_format=None,
        extra_edis=None,
        pdf_report=None,
    ):
        is_email = "email" in (self.env.context.get("sending_method") or ())
        sender = self.with_context(
            tbai_hide_email_xml=is_email and self._tbai_exclude_from_email(move)
        )
        return super(AccountMoveSend, sender)._get_default_mail_attachments_widget(
            move,
            mail_template,
            invoice_edi_format=invoice_edi_format,
            extra_edis=extra_edis,
            pdf_report=pdf_report,
        )

    def _get_placeholder_mail_attachments_data(
        self, move, invoice_edi_format=None, extra_edis=None
    ):
        result = super()._get_placeholder_mail_attachments_data(
            move, invoice_edi_format=invoice_edi_format, extra_edis=extra_edis
        )
        if (
            self.env.context.get("tbai_hide_email_xml")
            and "es_tbai" in (extra_edis or ())
            and not move.l10n_es_tbai_post_document_id.xml_attachment_id
        ):
            placeholder_id = f"placeholder_{move._l10n_es_tbai_get_attachment_name()}"
            result = [item for item in result if item["id"] != placeholder_id]
        return result

    def _get_invoice_extra_attachments_data(self, move):
        result = super()._get_invoice_extra_attachments_data(move)
        if self.env.context.get("tbai_hide_email_xml"):
            xml_id = move.l10n_es_tbai_post_document_id.xml_attachment_id.id
            if xml_id:
                result = [item for item in result if item["id"] != xml_id]
        return result

    def _get_mail_params(self, move, move_data):
        # TicketBAI or the customer's preference may change after the wizard opens.
        exclude_xml = self._tbai_exclude_from_email(move)
        if exclude_xml and (
            xml_id := move.l10n_es_tbai_post_document_id.xml_attachment_id.id
        ):
            move_data = dict(move_data)
            move_data["mail_attachments_widget"] = [
                item
                for item in move_data.get("mail_attachments_widget", [])
                if str(item["id"]) != str(xml_id)
                or item.get("manual")
                or item.get("mail_template_id")
            ]
        sender = self.with_context(tbai_hide_email_xml=exclude_xml)
        return super(AccountMoveSend, sender)._get_mail_params(move, move_data)
