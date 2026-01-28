{
    'name': 'Subcontract Order',
    'version': '1.0',
    'summary': 'Quản lý đơn gia công',
    'description': """
    Module custom dùng để quản lý:
    - Đơn gia công (subcontract.order)
    """,
    'depends': ['base', 'product', 'stock', 'uom', 'purchase'],
    'data': [
        'security/ir.model.access.csv',
        'views/subcontract_order_views.xml',
        'views/subcontract_order_line_views.xml',
        'views/subcontract_menu.xml',
    ],
    'application': True,
    'license': 'LGPL-3',
}