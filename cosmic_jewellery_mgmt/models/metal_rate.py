import logging
import random

from odoo import models, fields, api

_logger = logging.getLogger(__name__)


class MetalRate(models.Model):
    _name = 'metal.rate'
    _description = 'Metal Rate'
    _rec_name = 'date'

    date = fields.Date(string="Date", default=fields.Date.today())
    rate_24k = fields.Float(string="Rate 24k")
    rate_22k = fields.Float(string="Rate 22k")
    rate_18k = fields.Float(string="Rate 18k")

    _sql_constraints = [
        (
            'unique_date',
            'unique(date)',
            'Only one rates for one date',
        ),
    ]

    @api.model
    def cron_fetch_metal_rates(self):
        """This method is fetching the gold rates based on purity, need to add the API for getting the exact gold rates."""
        try:
            self.create({
                'rate_24k': random.randint(120, 170) * 100,
                'rate_22k': random.randint(100, 150) * 100,
                'rate_18k': random.randint(90, 130) * 100,
            })
        except Exception as e:
            _logger.info(f"Something happened while fetching metal rates: {e}")
            return True
        
        return True
