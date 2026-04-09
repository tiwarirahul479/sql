import logging

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    metal_purity_code = fields.Selection([("24k","24K"),("22k","22K"),("18k","18K")], string="Metal Purity Code", compute="_compute_metal_purity", store=True, readonly=True)
    gross_weight = fields.Float(string="Gross Weight(gm)")
    wastage_percent = fields.Float(string="Wastage %")
    wastage_weight = fields.Float(compute="_compute_vals", store=True, string="Wastage Weight(gm)")
    misc_weight = fields.Float(string="Misc Weight(gm)")
    net_weight = fields.Float(compute="_compute_vals", store=True, string="Net Weight(gm)")
    metal_rate = fields.Float(string="Metal Rate/gm")
    metal_value = fields.Float(compute="_compute_vals", store=True, string="Metal Value")
    making_rate = fields.Float(string="Making Rate")
    total_amount = fields.Float(compute="_compute_vals", store=True, string="Total Amount")

    @api.depends("gross_weight", "wastage_percent", "misc_weight", "metal_rate", "making_rate")
    def _compute_vals(self):
        for obj in self:
            obj.wastage_weight = obj.gross_weight * (obj.wastage_percent/100)
            obj.net_weight = obj.gross_weight + (obj.wastage_weight - obj.misc_weight)
            obj.metal_value = obj.net_weight * obj.metal_rate
            obj.total_amount = obj.metal_value + obj.making_rate
            obj.price_unit = obj.total_amount

    @api.depends("product_id")
    def _compute_metal_purity(self):
        for line in self:
            line.metal_purity_code = False
            if line.product_id:
                for val in line.product_id.product_template_attribute_value_ids:
                    if val.attribute_id.name.lower() == "purity":
                        line.metal_purity_code = val.name.lower()

                if line.metal_purity_code:
                    today_rate = self.env["metal.rate"].get_today_rate(line.metal_purity_code)
                    line.metal_rate = today_rate
                    line.price_unit = line.total_amount

    @api.onchange("product_id")
    def _onchange_product(self):
        self.product_qty = 1

    @api.constrains("product_qty")
    def _check_qty_one(self):
        for line in self:
            if line.product_qty and line.product_qty != 1:
                raise ValidationError(_("Purchase order line quantity must be 1."))

    @api.model_create_multi
    def create(self, vals_list):
        extra_list = []
        for vals in vals_list:
            if vals.get('product_qty', 0) > 1:
                old_qty = vals['product_qty']
                vals['product_qty'] = 1
                while (old_qty-1) > 0:
                    extra_list.append(vals)
                    old_qty -= 1

        vals_list.extend(extra_list)
        return super().create(vals_list)
    
    def action_print_barcode_label(self):
        self.ensure_one()
        if not self.product_id.barcode:
            return False
        return self.env.ref("cosmic_jewellery_mgmt.action_report_jewellery_barcode").report_action(self)


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def button_confirm(self):
        res = super().button_confirm()
        for obj in self:
            for line in obj.order_line:
                if line.product_id and not line.product_id.barcode:
                    seq = self.env.ref("cosmic_jewellery_mgmt.sequence_jewellery_barcode").next_by_id()
                    line.product_id.barcode = seq

        return res
