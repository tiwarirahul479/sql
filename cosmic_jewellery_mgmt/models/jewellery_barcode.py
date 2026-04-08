from odoo import api, fields, models
from odoo.exceptions import ValidationError


class JewelleryBarcode(models.Model):
    _name = "jewellery.barcode"
    _description = "Jewellery Barcode"
    _rec_name = "barcode_number"

    barcode_number = fields.Char(required=True, copy=False, index=True)
    product_id = fields.Many2one("product.product", required=True, ondelete="restrict")
    metal_purity_code = fields.Char(string="Metal Purity Code")

    gross_weight = fields.Float(string="Gross Weight (gm)")
    wastage_percent = fields.Float(string="Wastage %")
    wastage_weight = fields.Float(string="Wastage Weight (gm)")
    misc_weight = fields.Float(string="Misc Weight (gm)")
    net_weight = fields.Float(string="Net Weight (gm)")
    metal_rate = fields.Float(string="Metal Rate (per gram)")
    metal_value = fields.Float(string="Metal Value (₹)")
    making_rate = fields.Float(string="Making Rate (₹)")
    total_amount = fields.Float(string="Total Amount (₹)")

    purchase_line_id = fields.Many2one("purchase.order.line", ondelete="set null")
    sale_line_id = fields.Many2one("sale.order.line", ondelete="set null")
    state = fields.Selection(
        [("available", "Available"), ("sold", "Sold")],
        default="available",
        required=True,
        index=True,
    )

    _sql_constraints = [
        ("barcode_unique", "unique(barcode_number)", "Barcode must be unique."),
    ]

    @api.constrains("net_weight", "gross_weight", "wastage_weight", "misc_weight")
    def _check_weights(self):
        for rec in self:
            if rec.net_weight < 0:
                raise ValidationError("Net weight cannot be negative.")
