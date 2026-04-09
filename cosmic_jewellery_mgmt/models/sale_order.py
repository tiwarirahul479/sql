import logging

from odoo import models, fields, api

_logger = logging.getLogger(__name__)


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    metal_purity = fields.Selection(
        [("24k","24K"),("22k","22K"),("18k","18K")],
        compute="_compute_metal_purity",
        store=True,
        readonly=True,
        string="Metal Purity Code"
    )
    metal_rate = fields.Float(string="Metal Rate/gm")
    gross_weight = fields.Float(string="Gross Weight(gm)")
    wastage_percent = fields.Float(string="Wastage %")
    wastage_weight = fields.Float(compute="_compute_vals", string="Wastage Weight(gm)")
    misc_weight = fields.Float(string="Misc Weight(gm)")
    net_weight = fields.Float(compute="_compute_vals", string="Net Weight(gm)")
    metal_value = fields.Float(compute="_compute_vals", string="Metal Value")
    making_rate = fields.Float(string="Making Rate")
    total_amount = fields.Float(compute="_compute_vals", string="Total Amount")

    @api.depends("product_id")
    def _compute_metal_purity(self):
        for line in self:
            line.metal_purity = False
            if line.product_id:
                for val in line.product_id.product_template_attribute_value_ids:
                    if val.attribute_id.name.lower() == "purity":
                        line.metal_purity = val.name.lower()

                if line.metal_purity:
                    today_rate = self.env["metal.rate"].get_today_rate(line.metal_purity)
                    line.metal_rate = today_rate
                    line.price_unit = line.total_amount

    @api.depends("gross_weight", "wastage_percent", "misc_weight", "metal_rate", "making_rate")
    def _compute_vals(self):
        for obj in self:
            obj.wastage_weight = obj.gross_weight * (obj.wastage_percent/100)
            obj.net_weight = obj.gross_weight + (obj.wastage_weight - obj.misc_weight)
            obj.metal_value = obj.net_weight * obj.metal_rate
            obj.total_amount = obj.metal_value + obj.making_rate
            obj.price_unit = obj.total_amount
