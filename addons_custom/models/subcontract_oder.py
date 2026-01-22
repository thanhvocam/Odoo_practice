from odoo import models, fields, api

class SubcontractOrder(models.Model):
    _name = 'subcontract.order'
    _description = 'Subcontract Order'

    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        default='New'
    )

    state = fields.Selection(
        [
            ('draft', 'Nháp'),
            ('order', 'Đơn gia công'),
            ('tpmh', 'Chờ TPMH duyệt'),
            ('cfo', 'Chờ GĐTC duyệt'),
            ('ceo', 'Chờ TGĐ duyệt'),
            ('reject', 'Từ chối'),
            ('cancel', 'Huỷ'),
            ('done', 'Hoàn thành'),
        ],
        string='Trạng thái',
        default='draft',
        tracking=True
    )
    
    partner_id = fields.Many2one(
        'res.partner',
        string='Đơn vị gia công',
        required=True
    )

    user_id = fields.Many2one(
        'res.users',
        string='Người phụ trách',
        default=lambda self: self.env.user,
        required=True
    )

    warehouse_finished_id = fields.Many2one(
        'stock.warehouse',
        string='Kho thành phẩm',
        required=True
    )

    warehouse_material_id = fields.Many2one(
        'stock.warehouse',
        string='Kho NVL',
        required=True
    )

    date_create = fields.Date(
        string='Ngày tạo phiếu',
        default=fields.Date.today,
        required=True
    )

    date_planned = fields.Date(
        string='Ngày dự kiến'
    )

    date_done = fields.Date(
        string='Ngày hoàn thành',
        readonly=True
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id,
        required=True
    )

    amount_total = fields.Monetary(
        string='Tổng tiền',
        compute='_compute_amount_total',
        store=True
    )

    line_ids = fields.One2many(
        'subcontract.order.line',
        'subcontract_order_id',
        string='Dòng gia công'
    )

    material_line_ids = fields.One2many(
        'subcontract.material.order.line',
        'subcontract_material_order_id',
        string='Dòng NVL'
    )


    @api.depends(
        'line_ids.amount_subtotal',
        'material_line_ids.amount_subtotal'
    )
    def _compute_amount_total(self):
        for order in self:
            order.amount_total = (
                sum(order.line_ids.mapped('amount_subtotal')) +
                sum(order.material_line_ids.mapped('amount_subtotal'))
            )