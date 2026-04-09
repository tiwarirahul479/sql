
from odoo import models, fields, api


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    barcode_number = fields.Char()
    barcode_ref = fields.Many2one("jewellery.barcode")
    size = fields.Char()
    metal_purity = fields.Selection(
        [("24k","24K"),("22k","22K"),("18k","18K")],
        compute="_compute_metal_purity",
        store=True,
        readonly=True
    )
    metal_rate = fields.Float()
    gross_weight = fields.Float()
    wastage_percent = fields.Float()
    wastage_weight = fields.Float(compute="_compute_vals")
    misc_weight = fields.Float()
    net_weight = fields.Float(compute="_compute_vals")
    metal_value = fields.Float(compute="_compute_vals")
    making_rate = fields.Float()
    total_amount = fields.Float(compute="_compute_vals")

    @api.depends("gross_weight","wastage_percent","misc_weight","metal_rate","making_rate")
    def _compute_vals(self):
        for obj in self:
            obj.wastage_weight = obj.gross_weight * (obj.wastage_percent/100)
            obj.net_weight = obj.gross_weight + (obj.wastage_weight - obj.misc_weight)
            obj.metal_value = obj.net_weight * obj.metal_rate
            obj.total_amount = obj.metal_value + obj.making_rate

    @api.onchange("barcode_number")
    def _onchange_barcode(self):
        bc = self.env["jewellery.barcode"].search([("name","=",self.barcode_number),("is_sold","=",False)], limit=1)
        if bc:
            self.barcode_ref = bc
            self.product_id = bc.product_id
            self.gross_weight = bc.gross_weight
            self.net_weight = bc.net_weight
            self.metal_purity = bc.metal_purity
            self.metal_rate = self.env["metal.rate"].get_today_rate(bc.metal_purity)

    def _action_launch_stock_rule(self):
        res = super()._action_launch_stock_rule()
        for obj in self:
            if obj.barcode_ref:
                obj.barcode_ref.is_sold = True
        return res

    @api.depends("product_id")
    def _compute_metal_purity(self):
        for line in self:
            line.metal_purity = False
            if line.product_id:
                for val in line.product_id.product_template_attribute_value_ids:
                    if val.attribute_id.name.lower() == "purity":
                        line.metal_purity = val.name.lower()