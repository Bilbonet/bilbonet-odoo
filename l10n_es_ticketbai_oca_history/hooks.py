# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import SUPERUSER_ID, api

from .models import (
    lroe_operation,
    lroe_operation_response,
    ticketbai_invoice,
    ticketbai_invoice_customer,
    ticketbai_response,
)

HISTORY_CLASSES = (
    ticketbai_invoice.TicketBAIInvoice,
    ticketbai_invoice_customer.TicketBAICustomer,
    ticketbai_response.TicketBAIResponse,
    ticketbai_response.TicketBAIResponseMessage,
    lroe_operation.LROEChapter,
    lroe_operation.LROEOperation,
    lroe_operation_response.LROEOperationResponse,
    lroe_operation_response.LROEOperationResponseLine,
)
MODULE = "l10n_es_ticketbai_oca_history"


def post_init_hook(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})
    data = env["ir.model.data"]
    kept_fields = env["ir.model.fields"]

    # noupdate prevents Odoo from removing these dynamically registered IDs
    # during the installation cleanup, before the source modules are removed.
    def own(record, name):
        if not record:
            return
        existing = data.search([("module", "=", MODULE), ("name", "=", name)], limit=1)
        vals = {"model": record._name, "res_id": record.id, "noupdate": True}
        if existing:
            existing.write(vals)
        else:
            data.create(dict(vals, module=MODULE, name=name))

    for cls in HISTORY_CLASSES:
        model = env["ir.model"]._get(cls._name)
        own(model, "model_" + cls._name.replace(".", "_"))
        names = {field.name for field in cls._field_definitions}
        fields_to_keep = model.field_id.filtered(
            lambda field, names=names: field.name in names
        )
        kept_fields |= fields_to_keep
        for field in fields_to_keep:
            own(field, f"field_{cls._name.replace('.', '_')}__{field.name}")
        access = env["ir.model.access"].create(
            {
                "name": "history read " + cls._name,
                "model_id": model.id,
                "group_id": env.ref("account.group_account_user").id,
                "perm_read": True,
                "perm_write": False,
                "perm_create": False,
                "perm_unlink": False,
            }
        )
        own(access, "access_" + cls._name.replace(".", "_"))

    for selection in env["ir.model.fields.selection"].search(
        [("field_id", "in", kept_fields.ids)]
    ):
        own(selection, "selection_%s" % selection.id)
    for chapter in env["lroe.chapter"].search([]):
        own(chapter, "chapter_%s" % chapter.id)
    relation = env["ir.model.relation"]
    relation._reflect_relation(
        env["lroe.operation"], "account_invoice_lroe_operation_rel", MODULE
    )

    for model_name, domain in (
        ("tbai.invoice", "[('company_id', 'in', company_ids)]"),
        (
            "tbai.invoice.customer",
            "[('tbai_invoice_id.company_id', 'in', company_ids)]",
        ),
        ("tbai.response", "[('tbai_invoice_id.company_id', 'in', company_ids)]"),
        (
            "tbai.response.message",
            "[('tbai_response_id.tbai_invoice_id.company_id', 'in', company_ids)]",
        ),
        ("lroe.operation", "[('company_id', 'in', company_ids)]"),
        (
            "lroe.operation.response",
            "[('lroe_operation_id.company_id', 'in', company_ids)]",
        ),
        (
            "lroe.operation.response.line",
            "[('lroe_response_id.lroe_operation_id.company_id', 'in', company_ids)]",
        ),
    ):
        rule = env["ir.rule"].create(
            {
                "name": "History company " + model_name,
                "model_id": env["ir.model"]._get(model_name).id,
                "domain_force": domain,
            }
        )
        own(rule, "rule_" + model_name.replace(".", "_"))
