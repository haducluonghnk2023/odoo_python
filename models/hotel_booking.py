from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class HotelBooking(models.Model):
    _name = "hotel.booking"
    _description = "Phiếu đặt phòng"

    code = fields.Char(string="Mã đặt phòng")

    check_in = fields.Date(
        string="Ngày nhận phòng",
        default=fields.Date.today
    )
    check_out = fields.Date(string="Ngày trả phòng")

    duration = fields.Integer(
        string="Số đêm lưu trú",
        compute="_compute_duration",
        store=True
    )

    total_amount = fields.Integer(
        string="Tổng thành tiền",
        compute="_compute_total_amount",
        store=True
    )

    state = fields.Selection(
        [
            ('draft', 'Nháp'),
            ('confirmed', 'Đã xác nhận'),
            ('done', 'Hoàn thành')
        ],
        default='draft',
        readonly=True
    )

    customer_id = fields.Many2one("hotel.customer", string="Khách hàng")
    room_id = fields.Many2one("hotel.room", string="Phòng")
    service_ids = fields.Many2many("hotel.service", string="Dịch vụ sử dụng")

    # ================= COMPUTE =================

    @api.depends('check_in', 'check_out')
    def _compute_duration(self):
        for rec in self:
            if rec.check_in and rec.check_out:
                rec.duration = (rec.check_out - rec.check_in).days
            else:
                rec.duration = 0

    @api.depends('duration', 'room_id.price_per_night', 'service_ids.price')
    def _compute_total_amount(self):
        for rec in self:
            room_cost = rec.duration * rec.room_id.price_per_night if rec.room_id else 0
            service_cost = sum(rec.service_ids.mapped('price'))
            rec.total_amount = room_cost + service_cost

    @api.onchange('room_id')
    def _onchange_room_id(self):
        if self.room_id and self.room_id.status == 'maintenance':
            return {
                'warning': {
                    'title': 'Cảnh báo',
                    'message': 'Phòng này đang bảo trì, vui lòng chọn phòng khác!'
                }
            }

    @api.onchange('check_in')
    def _onchange_check_in(self):
        if self.check_in:
            self.check_out = self.check_in + timedelta(days=1)

    @api.constrains('check_in', 'check_out')
    def _check_dates(self):
        for rec in self:
            if rec.check_in and rec.check_out and rec.check_out <= rec.check_in:
                raise ValidationError("Ngày trả phòng không hợp lệ!")

    @api.constrains('room_id')
    def _check_room_status(self):
        for rec in self:
            if rec.room_id and rec.room_id.status == 'occupied':
                raise ValidationError("Phòng này đang có khách ở!")
