{
    'name': 'Subcontract Order',
    'version': '1.0',
    'summary': 'Quản lý đơn gia công',
    'description': """
    Module custom dùng để quản lý:
    - Đơn gia công (subcontract.order)
    """,
    'author': 'Student',
    'category': 'Operations',
    'depends': [
        'base',        
        'product',     
        'stock',      
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/subcontract_order_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}