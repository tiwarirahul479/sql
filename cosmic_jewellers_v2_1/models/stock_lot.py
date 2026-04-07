
from odoo import models, fields

class StockLot(models.Model):
    _inherit = 'stock.lot'

    gross_weight = fields.Float()
    net_weight = fields.Float()
    making_rate = fields.Float()
