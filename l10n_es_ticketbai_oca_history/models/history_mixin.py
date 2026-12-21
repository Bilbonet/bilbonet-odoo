# Copyright 2026 Jesus Ramiro <jesus@bilbonet.net>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import models


class HistoricalModel(models.AbstractModel):
    _name = "ticketbai.history.mixin"
    _description = "TicketBAI history registry helper"

    @classmethod
    def _build_model(cls, pool, cr):
        if cls._name == "ticketbai.history.mixin":
            return models.BaseModel._build_model.__func__(cls, pool, cr)
        # Registry construction is per database; do not shadow the original model
        # while its module is loaded, including the uninstall transaction.
        cr.execute(
            "SELECT 1 FROM ir_module_module WHERE name = %s AND state IN %s",
            (
                cls._history_source,
                ("installed", "to upgrade", "to remove"),
            ),
        )
        if cr.fetchone():
            return pool.get(cls._name) or pool["base"]
        return models.BaseModel._build_model.__func__(cls, pool, cr)
