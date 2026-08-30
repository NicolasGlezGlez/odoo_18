from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    orion_note = fields.Text()
