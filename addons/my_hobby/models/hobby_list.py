from odoo import models, fields

class HobbyList(models.Model):
    _name = "hobby.list"
    _description = "Daftar Hobi"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string="Nama Hobi", required=True)
    description = fields.Text(string="Deskripsi")
