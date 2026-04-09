from odoo import models, fields, api


class JewelleryBarcode(models.Model):
    _name = "jewellery.barcode"
    _description = "Unique Jewellery Item"
    name = fields.Char(required=True, copy=False, string="Barcode Number")
    product_id = fields.Many2one("product.product", required=True)
    purchase_line_id = fields.Many2one("purchase.order.line")
    # metal_purity = fields.Char()
    metal_purity = fields.Selection(
        [("24k","24K"),("22k","22K"),("18k","18K")],
        compute="_compute_metal_purity",
        store=True,
        readonly=True
    )
    gross_weight = fields.Float()
    net_weight = fields.Float()
    is_sold = fields.Boolean(default=False)

    @api.depends("product_id")
    def _compute_metal_purity(self):
        for line in self:
            line.metal_purity = False
            if line.product_id:
                for val in line.product_id.product_template_attribute_value_ids:
                    if val.attribute_id.name.lower() == "purity":
                        line.metal_purity = val.name.lower()