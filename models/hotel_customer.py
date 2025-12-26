from odoo import models, fields

class HotelCustomer(models.Model):
    _name = "hotel.customer"
    _description = "Khách hàng"

    name = fields.Char(string="Tên khách hàng", required=True)
    identity_card = fields.Char(string="CMND / CCCD")
    phone = fields.Char(string="Số điện thoại")

    class HotelCustomer(models.Model):
        _name = "hotel.customer"

        _sql_constraints = [
            ('identity_unique', 'unique(identity_card)', 'CMND/CCCD đã tồn tại!')
        ]

