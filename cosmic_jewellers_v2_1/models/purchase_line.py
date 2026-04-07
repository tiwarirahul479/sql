
from odoo import models, fields, api

class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    gross_weight = fields.Float()
    wastage_percent = fields.Float()
    wastage_weight = fields.Float(compute="_compute_weights")
    misc_weight = fields.Float()
    net_weight = fields.Float(compute="_compute_weights")
    making_rate = fields.Float()
    barcode = fields.Char()

    @api.depends('gross_weight','wastage_percent','misc_weight')
    def _compute_weights(self):
        for rec in self:
            rec.wastage_weight = rec.gross_weight * (rec.wastage_percent/100)
            rec.net_weight = rec.gross_weight - (rec.wastage_weight + rec.misc_weight)


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def button_confirm(self):
        res = super().button_confirm()
        seq = self.env['ir.sequence']
        for order in self:
            for line in order.order_line:
                if not line.barcode:
                    line.barcode = seq.next_by_code('jewellery.barcode')
        return res
