# -*- coding: utf-8 -*-
# from odoo import http


# class MyHobby(http.Controller):
#     @http.route('/my_hobby/my_hobby', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/my_hobby/my_hobby/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('my_hobby.listing', {
#             'root': '/my_hobby/my_hobby',
#             'objects': http.request.env['my_hobby.my_hobby'].search([]),
#         })

#     @http.route('/my_hobby/my_hobby/objects/<model("my_hobby.my_hobby"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('my_hobby.object', {
#             'object': obj
#         })

