
{
    'name': 'Cosmic Jewellers V2.1',
    'version': '2.1',
    'summary': 'Jewellery Management Solution',
    'author': 'Rahul',
    'depends': ['sale', 'purchase', 'stock', 'product', 'barcodes'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/metal_rate_views.xml',
        'views/purchase_views.xml',
        'views/sale_views.xml',
        'report/barcode_report.xml',
    ],
    'installable': True,
    'application': True,
}
