
from odoo import models, fields

class MetalRate(models.Model):
    _name = 'metal.rate'
    _description = 'Metal Rate'

    date = fields.Date(required=True)
    rate_24k = fields.Float()
    rate_22k = fields.Float()
    rate_18k = fields.Float()
