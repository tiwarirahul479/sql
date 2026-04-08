from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

from . import jewellery_utils


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    barcode_number = fields.Char(string="Barcode")
    jewellery_barcode_id = fields.Many2one("jewellery.barcode", string="Barcode Record")
    metal_purity_code = fields.Char(string="Metal Purity Code", compute="_compute_metal_purity", store=True)
    metal_rate = fields.Float(string="Metal Rate (per gram)", compute="_compute_metal_rate", store=True)
    gross_weight = fields.Float(string="Gross Weight (gm)")
    wastage_percent = fields.Float(string="Wastage %")
    wastage_weight = fields.Float(string="Wastage Weight (gm)", compute="_compute_wastage_weight", store=True)
    misc_weight = fields.Float(string="Misc Weight (gm)")
    net_weight = fields.Float(string="Net Weight (gm)", compute="_compute_net_weight", store=True)
    metal_value = fields.Float(string="Metal Value (₹)", compute="_compute_metal_value", store=True)
    making_rate = fields.Float(string="Making Rate (₹)")
    total_amount = fields.Float(string="Total Amount (₹)", compute="_compute_total_amount", store=True)

    @api.depends("product_id")
    def _compute_metal_purity(self):
        for line in self:
            line.metal_purity_code = jewellery_utils.extract_purity_code(line.product_id) or False

    @api.depends("metal_purity_code", "order_id.date_order")
    def _compute_metal_rate(self):
        rate_model = self.env["metal.rate"]
        for line in self:
            line.metal_rate = 0.0
            if not line.metal_purity_code:
                continue
            rate_field = jewellery_utils.purity_to_rate_field(line.metal_purity_code)
            if not rate_field:
                continue
            target_date = fields.Date.context_today(line)
            rate = rate_model.search([("date", "=", target_date)], limit=1)
            if not rate:
                rate = rate_model.search([], order="date desc", limit=1)
            if rate:
                line.metal_rate = getattr(rate, rate_field, 0.0)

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
            if line.product_uom_qty:
                line.price_unit = line.total_amount

    @api.onchange("barcode_number")
    def _onchange_barcode_number(self):
        for line in self:
            if not line.barcode_number:
                line.jewellery_barcode_id = False
                return
            barcode = self.env["jewellery.barcode"].search(
                [("barcode_number", "=", line.barcode_number), ("state", "=", "available")],
                limit=1,
            )
            if not barcode:
                raise UserError("Barcode not found or already sold.")

            line.jewellery_barcode_id = barcode.id
            line.product_id = barcode.product_id
            line.product_uom_qty = 1
            line.gross_weight = barcode.gross_weight
            line.wastage_percent = barcode.wastage_percent
            line.misc_weight = barcode.misc_weight
            line.making_rate = barcode.making_rate

    @api.constrains("net_weight")
    def _check_net_weight(self):
        for line in self:
            if line.net_weight < 0:
                raise ValidationError("Net weight cannot be negative.")


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        for order in self:
            for line in order.order_line:
                barcode = line.jewellery_barcode_id
                if barcode and barcode.state == "sold":
                    raise UserError("One or more barcode items are already sold.")
        res = super().action_confirm()
        for order in self:
            for line in order.order_line:
                barcode = line.jewellery_barcode_id
                if barcode:
                    barcode.state = "sold"
                    barcode.sale_line_id = line.id
        return res
