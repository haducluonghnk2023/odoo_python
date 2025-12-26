from odoo import models, fields

class HotelRoom(models.Model):
    _name = "hotel.room"
    _description = "Phòng khách sạn"

    name = fields.Char(string="Số phòng", required=True)
    floor = fields.Integer(string="Tầng")
    price_per_night = fields.Integer(string="Giá thuê 1 đêm")
    status = fields.Selection(
        [
            ('available', 'Trống'),
            ('occupied', 'Đang ở'),
            ('maintenance', 'Bảo trì')
        ],
        string="Trạng thái",
        default='available'
    )

    type_id = fields.Many2one(
        comodel_name="hotel.room.type",
        string="Loại phòng"
    )
    
    class HotelRoom(models.Model):
        _name = "hotel.room"

        _sql_constraints = [
            ('room_name_unique', 'unique(name)', 'Tên phòng đã tồn tại!'),
            ('price_positive', 'CHECK(price_per_night > 0)', 'Giá phòng phải lớn hơn 0!')
        ]
