from odoo import models, fields, api
import random
import logging

_logger = logging.getLogger(__name__)

class MetalRate(models.Model):
    _name = "metal.rate"
    _description = "Daily Metal Rate"
    _order = "date desc"

    date = fields.Date(default=fields.Date.today, required=True)
    rate_24k = fields.Float(required=True)
    rate_22k = fields.Float(required=True)
    rate_18k = fields.Float(required=True)

    _sql_constraints = [("unique_date","unique(date)","Rate exists for this date.")]

    @api.model
    def fetch_rates(self,last,today):
        if last:
            vals = {
                "date": today,
                "rate_24k": round(last.rate_24k + random.randint(50, 150), 2),
                "rate_22k": round(last.rate_22k + random.randint(40, 120), 2),
                "rate_18k": round(last.rate_18k + random.randint(30, 90), 2),
            }
        else:
            vals = {
                "date": today,
                "rate_24k": 6500,
                "rate_22k": 6000,
                "rate_18k": 5200,
            }
        return vals


    @api.model
    def get_today_rate(self, purity):
        today = fields.Date.today()
        rec = self.search([("date", "=", today)], limit=1)
        if rec:
            return getattr(rec, f"rate_{purity.lower()}", 0.0)
        last = self.search([], order="date desc", limit=1)

        vals = self.fetch_rates(last,today)
        _logger.info(f"----Fetch Rates--{vals}-----------")

        rec = self.create(vals)
        return getattr(rec, f"rate_{purity.lower()}", 0.0)
    

    @api.model
    def cron_generate_daily_rate(self):
        today = fields.Date.today()

        if self.search([("date", "=", today)], limit=1):
            return
        last = self.search([], order="date desc", limit=1)
        vals = self.fetch_rates(last,today)

        _logger.info(f"----Cron Fetch Rates--{vals}-----------")

        self.create(vals)
