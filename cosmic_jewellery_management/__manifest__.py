
{
    "name": "Cosmic Jewellery Management",
    "version": "1.0.0",
    "depends": ["sale_management","purchase","stock","product","barcodes"],
    "summary": "Jewellery operations with barcode-based inventory and gold-rate pricing",
    "category": "Operations/Jewellery",
    "data": [
            "security/ir.model.access.csv",
            "data/sequences.xml",
            "views/metal_rate_views.xml",
            "views/jewellery_barcode_views.xml",
            "views/purchase_order_views.xml",
            "views/sale_order_views.xml",
            "views/purchase_button_patch.xml",
            "reports/jewellery_barcode_report.xml",
            "data/report_action.xml",
            "data/cron_gold_rate.xml",
            ],
    "demo": [
            "demo/demo.xml"
            ],
    "application": True
}
