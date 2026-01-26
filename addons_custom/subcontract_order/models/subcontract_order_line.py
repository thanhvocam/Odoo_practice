from odoo import models, fields, api

class SubcontractOrderLine(models.Model):
    _name = 'subcontract.order.line'
    _description = 'Subcontract Order Line'

    subcontract_order_id = fields.Many2one(
        'subcontract.order',
        string='Đơn gia công',
        required=True
    )
    
    service_type_id = fields.Many2one(
        'product.product',
        string='Dịch vụ gia công',
        required=True
    )


    product_id = fields.Many2one(
        'product.product',
        string='Sản phẩm',
        required=True
    )   

   
    measurement_id = fields.Many2one(
        'uom.uom',
        string='Đơn vị tính',
        required=True
    )

    quantity = fields.Float(
        string='Số lượng',
        required=True,
    )

    monetary_value = fields.Monetary(
        string='Đơn giá',
        required=True,
    )

    total_amount = fields.Monetary(
        string='Thành tiền',
        compute='_compute_total_amount',
        store=True
    )

    state = fields.Selection(
        [
            ('draft', 'Nháp'),
            ('subcontract', 'Đơn gia công'),
            ('wait_tpmh', 'Chờ TPMH duyệt'),
            ('wait_cfo', 'Chờ GĐTC duyệt'),
            ('wait_ceo', 'Chờ TGĐ duyệt'),
            ('reject', 'Từ chối'),
            ('cancel', 'Huỷ'),
            ('done', 'Hoàn thành'),
        ],
        string='Trạng thái',
        default='draft',
        tracking=True
    )

    currency_id = fields.Many2one(
        'res.currency',
        related='subcontract_order_id.currency_id',
        store=True,
        readonly=True
    )

    @api.depends('quantity', 'monetary_value')
    def _compute_total_amount(self):
        for line in self:
            line.total_amount = line.quantity * line.monetary_value