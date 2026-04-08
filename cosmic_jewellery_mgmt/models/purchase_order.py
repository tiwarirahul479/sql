import logging
import datetime

from odoo import models, fields, api

_logger = logging.getLogger(__name__)


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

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
            
            if not vals.get('price_unit'):
                _logger.info(f"===={datetime.date.today()}")
                _logger.info(f"===={fields.Date.today()}")
                gold_price_id = self.env["metal.rate"].search(['date', '=', datetime.date.today()])
                # gold_price_id = self.env["metal.rate"].search(['date', '=', fields.Date.today()])
                if not gold_price_id:
                    self.env["metal.rate"].cron_fetch_metal_rates()
                    gold_price_id = self.env["metal.rate"].search(['date', '=', datetime.date.today()])
                    # gold_price_id = self.env["metal.rate"].search(['date', '=', fields.Date.today()])
                
                _logger.info(f"==={gold_price_id=}")

                product_uid = vals.get('product_id')
                product_id = self.env['product.product'].browse(int(product_uid))
                _logger.info(f"==={product_id=}")

                attribute_names = product_id.product_template_attribute_value_ids.mapped('name')
                _logger.info(f"==={attribute_names=}")

                attribute_selected = [a_name.upper() for a_name in attribute_names if a_name.upper().endswith("K")]
                _logger.info(f"==={attribute_selected=}")

                if attribute_selected[0] == "24K":
                    vals['price_unit'] = gold_price_id.rate_24k
                elif attribute_selected[0] == "22K":
                    vals['price_unit'] = gold_price_id.rate_22k
                else:
                    vals['price_unit'] = gold_price_id.rate_18k

        vals_list.extend(extra_list)
        _logger.info(f"==={vals_list=}")
        return super().create(vals_list)


    def write(self, vals):
        _logger.info(f"===line==={vals=}")
        if vals.get('order_line'):
            for line in vals['order_line']:
                for l in line:
                    if isinstance(l, dict):
                        if l.get('product_qty', 0) > 1:
                            pass


