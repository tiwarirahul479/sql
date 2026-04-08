# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Cosmic Jewellery Management Solution',
    'version': '1.0.0',
    'category': 'Sales/Sales',
    'sequence': 1,
    'license': 'Other proprietary',
    'summary': 'Cosmic Jewellery Management Solution',
    'description': """Cosmic Jewellery Management Solution""",
    'depends': ['sale_management', 'purchase', 'stock', 'product', 'barcodes'],
    'data': [
        'security/ir.model.access.csv',

        'data/cron.xml',
        'data/barcode_sequence.xml',

        'views/metal_rate_view.xml',
        'views/purchase_order_view.xml',
        'views/sale_order_view.xml',
        'views/jewellery_barcode_view.xml',

        'report/jewellery_barcode_report.xml',
    ],
    'application': True
}
