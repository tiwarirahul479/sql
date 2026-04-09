from odoo import models, fields, api


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"
    barcode_id = fields.Many2one("jewellery.barcode")
    # metal_purity = fields.Selection([("24k","24K"),("22k","22K"),("18k","18K")])
    metal_purity = fields.Selection(
        [("24k","24K"),("22k","22K"),("18k","18K")],
        compute="_compute_metal_purity",
        store=True,
        readonly=True
    )
    gross_weight = fields.Float()
    wastage_percent = fields.Float()
    wastage_weight = fields.Float(compute="_compute_vals", store=True)
    misc_weight = fields.Float()
    net_weight = fields.Float(compute="_compute_vals", store=True)
    metal_rate = fields.Float()
    metal_value = fields.Float(compute="_compute_vals", store=True)
    making_rate = fields.Float()
    total_amount = fields.Float(compute="_compute_vals", store=True)

    @api.depends("gross_weight","wastage_percent","misc_weight","metal_rate","making_rate")
    def _compute_vals(self):
        for obj in self:
            obj.wastage_weight = obj.gross_weight * (obj.wastage_percent/100)
            obj.net_weight = obj.gross_weight + (obj.wastage_weight - obj.misc_weight)
            obj.metal_value = obj.net_weight * obj.metal_rate
            obj.total_amount = obj.metal_value + obj.making_rate

    @api.onchange("product_id")
    def _onchange_product(self):
        self.product_qty = 1

    def button_confirm(self):
        res = super().button_confirm()
        for obj in self:
            if not obj.barcode_id:
                seq = self.env.ref("cosmic_jewellery_management.seq_jewellery_barcode").next_by_id()
                bc = self.env["jewellery.barcode"].create({
                    "name": seq,
                    "product_id": obj.product_id.id,
                    "purchase_line_id": obj.id,
                    "metal_purity": obj.metal_purity,
                    "gross_weight": obj.gross_weight,
                    "net_weight": obj.net_weight
                })
                obj.barcode_id = bc.id
        return res
    
    def _prepare_add_missing_fields(self, values):
        res = super()._prepare_add_missing_fields(values)
        res["display_type"] = False
        return res

    def _merge_purchase_order_line(self):
        return False
    
    def action_print_barcode(self):
        return self.env.ref(
            "cosmic_jewellery_management.action_jewellery_barcode_report"
        ).report_action(self)


    @api.depends("product_id")
    def _compute_metal_purity(self):
        for line in self:
            line.metal_purity = False
            if line.product_id:
                for val in line.product_id.product_template_attribute_value_ids:
                    if val.attribute_id.name.lower() == "purity":
                        line.metal_purity = val.name.lower()


class StockMoveLine(models.Model):
    _inherit = "stock.move.line"

    barcode_ref = fields.Many2one("jewellery.barcode", string="Jewellery Barcode")