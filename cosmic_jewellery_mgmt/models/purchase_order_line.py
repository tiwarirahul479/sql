from odoo import api, fields, models
from odoo.exceptions import ValidationError

from . import jewellery_utils


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    metal_purity_code = fields.Char(string="Metal Purity Code", compute="_compute_metal_purity", store=True)
    metal_rate = fields.Float(string="Metal Rate (per gram)")
    gross_weight = fields.Float(string="Gross Weight (gm)")
    wastage_percent = fields.Float(string="Wastage %")
    wastage_weight = fields.Float(string="Wastage Weight (gm)", compute="_compute_wastage_weight", store=True)
    misc_weight = fields.Float(string="Misc Weight (gm)")
    net_weight = fields.Float(string="Net Weight (gm)", compute="_compute_net_weight", store=True)
    metal_value = fields.Float(string="Metal Value (₹)", compute="_compute_metal_value", store=True)
    making_rate = fields.Float(string="Making Rate (₹)")
    total_amount = fields.Float(string="Total Amount (₹)", compute="_compute_total_amount", store=True)

    barcode_number = fields.Char(string="Barcode", copy=False, readonly=True, index=True)
    jewellery_barcode_id = fields.Many2one("jewellery.barcode", string="Barcode Record", copy=False)

    @api.depends("product_id")
    def _compute_metal_purity(self):
        for line in self:
            line.metal_purity_code = jewellery_utils.extract_purity_code(line.product_id) or False

    @api.depends("gross_weight", "wastage_percent")
    def _compute_wastage_weight(self):
        for line in self:
            line.wastage_weight = line.gross_weight * (line.wastage_percent / 100.0)

    @api.depends("gross_weight", "wastage_weight", "misc_weight")
    def _compute_net_weight(self):
        for line in self:
            line.net_weight = line.gross_weight - (line.wastage_weight + line.misc_weight)

    @api.depends("net_weight", "metal_rate")
    def _compute_metal_value(self):
        for line in self:
            line.metal_value = line.net_weight * line.metal_rate

    @api.depends("metal_value", "making_rate")
    def _compute_total_amount(self):
        for line in self:
            line.total_amount = line.metal_value + line.making_rate

    @api.onchange("product_id")
    def _onchange_product_id_enforce_qty(self):
        for line in self:
            if line.product_id:
                line.product_qty = 1
                if line.product_uom:
                    line.product_uom_qty = 1

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("product_qty") not in (None, 1):
                vals["product_qty"] = 1
            if vals.get("product_uom_qty") not in (None, 1):
                vals["product_uom_qty"] = 1
        return super().create(vals_list)

    def write(self, vals):
        if vals.get("product_qty") not in (None, 1):
            vals["product_qty"] = 1
        if vals.get("product_uom_qty") not in (None, 1):
            vals["product_uom_qty"] = 1
        return super().write(vals)

    @api.constrains("product_qty", "product_uom_qty")
    def _check_qty_one(self):
        for line in self:
            if line.product_qty and line.product_qty != 1:
                raise ValidationError("Purchase order line quantity must be 1 for jewellery items.")
            if line.product_uom_qty and line.product_uom_qty != 1:
                raise ValidationError("Purchase order line quantity must be 1 for jewellery items.")

    def action_download_barcode_label(self):
        self.ensure_one()
        if not self.barcode_number:
            return False
        return self.env.ref("cosmic_jewellery_mgmt.action_report_jewellery_barcode").report_action(self)


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def button_confirm(self):
        res = super().button_confirm()
        for order in self:
            order._generate_jewellery_barcodes()
        return res

    def _generate_jewellery_barcodes(self):
        sequence = self.env["ir.sequence"]
        for line in self.order_line:
            if line.barcode_number:
                continue
            if not line.product_id:
                continue
            barcode = sequence.next_by_code("jewellery.barcode")
            if not barcode:
                continue
            line.barcode_number = barcode
            record = self.env["jewellery.barcode"].create(
                {
                    "barcode_number": barcode,
                    "product_id": line.product_id.id,
                    "metal_purity_code": line.metal_purity_code,
                    "gross_weight": line.gross_weight,
                    "wastage_percent": line.wastage_percent,
                    "wastage_weight": line.wastage_weight,
                    "misc_weight": line.misc_weight,
                    "net_weight": line.net_weight,
                    "metal_rate": line.metal_rate,
                    "metal_value": line.metal_value,
                    "making_rate": line.making_rate,
                    "total_amount": line.total_amount,
                    "purchase_line_id": line.id,
                }
            )
            line.jewellery_barcode_id = record.id
