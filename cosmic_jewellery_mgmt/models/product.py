import logging

from odoo import models, api
from odoo.osv import expression

_logger = logging.getLogger(__name__)


class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.model
    def name_search(self, name='', args=None, operator='ilike', limit=100):
        args = args or []
        res = super().name_search(name=name, args=args, operator=operator, limit=limit)
        if name:
            domain = expression.AND([args, [('barcode', operator, name)]])
            products = self.search(domain, limit=limit)
            res_ids = {rid for rid, _ in res}
            for product in products:
                if product.id not in res_ids:
                    res.append((product.id, product.display_name))
                    res_ids.add(product.id)
                    if limit and len(res) >= limit:
                        break

        return res
