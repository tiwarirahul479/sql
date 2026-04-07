
from odoo import models, fields, api
from datetime import date

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    barcode = fields.Char()
    gross_weight = fields.Float()
    wastage_percent = fields.Float()
    wastage_weight = fields.Float(compute="_compute_values")
    misc_weight = fields.Float()
    net_weight = fields.Float(compute="_compute_values")
    making_rate = fields.Float()
    metal_rate = fields.Float()
    metal_value = fields.Float(compute="_compute_values")
    total_amount = fields.Float(compute="_compute_values")

    @api.onchange('barcode')
    def _onchange_barcode(self):
        lot = self.env['stock.lot'].search([('name','=',self.barcode)], limit=1)
        if lot:
            self.gross_weight = lot.gross_weight
            self.net_weight = lot.net_weight
            self.making_rate = lot.making_rate

    @api.depends('gross_weight','wastage_percent','misc_weight','metal_rate','making_rate')
    def _compute_values(self):
        for rec in self:
            rec.wastage_weight = rec.gross_weight * (rec.wastage_percent/100)
            rec.net_weight = rec.gross_weight - (rec.wastage_weight + rec.misc_weight)
            rec.metal_value = rec.net_weight * rec.metal_rate
            rec.total_amount = rec.metal_value + rec.making_rate
