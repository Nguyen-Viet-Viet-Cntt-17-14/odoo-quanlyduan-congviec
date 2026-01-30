# -*- coding: utf-8 -*-
# from odoo import http


# class QuanLyDuAnThucTap(http.Controller):
#     @http.route('/quan_ly_du_an_thuc_tap/quan_ly_du_an_thuc_tap', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/quan_ly_du_an_thuc_tap/quan_ly_du_an_thuc_tap/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('quan_ly_du_an_thuc_tap.listing', {
#             'root': '/quan_ly_du_an_thuc_tap/quan_ly_du_an_thuc_tap',
#             'objects': http.request.env['quan_ly_du_an_thuc_tap.quan_ly_du_an_thuc_tap'].search([]),
#         })

#     @http.route('/quan_ly_du_an_thuc_tap/quan_ly_du_an_thuc_tap/objects/<model("quan_ly_du_an_thuc_tap.quan_ly_du_an_thuc_tap"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('quan_ly_du_an_thuc_tap.object', {
#             'object': obj
#         })
