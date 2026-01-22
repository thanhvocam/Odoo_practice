from odoo import models, fields, api

class SubcontractMaterialOrderLine(models.Model):
    _name = 'subcontract.material.order.line'
    _description = 'Subcontract Material Order Line'

    subcontract_material_order_id = fields.Many2one(
        'subcontract.order',
        string='Subcontract Order',
        required=True,
        ondelete='cascade'
    )

    product_id = fields.Many2one(
        'product.product',
        string='Nguyên vật liệu',
        required=True
    )

    uom_id = fields.Many2one(
        'uom.uom',
        string='Đơn vị tính',
        required=True
    )

    quantity = fields.Float(
        string='Số lượng',
        default=1.0,
        required=True
    )

    price_unit = fields.Monetary(
        string='Đơn giá',
        required=True
    )

    currency_id = fields.Many2one(
        related='subcontract_material_order_id.currency_id',
        store=True
    )

    amount_subtotal = fields.Monetary(
        string='Thành tiền',
        compute='_compute_subtotal',
        store=True
    )

    @api.depends('quantity', 'price_unit')
    def _compute_subtotal(self):
        for line in self:
            line.amount_subtotal = line.quantity * line.price_unit