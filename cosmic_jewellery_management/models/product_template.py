from odoo import models, fields, api


class ProductTemplate(models.Model):
    _inherit = "product.template"

    def _get_combination_name(self, combination=False, display_currency=False):
        name = super()._get_combination_name(combination, display_currency)
        if combination:
            attrs = ", ".join(combination._get_combination_variant_values().mapped("name"))
            return f"{name} ({attrs})"
        return name