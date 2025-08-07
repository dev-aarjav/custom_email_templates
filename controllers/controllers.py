# -*- coding: utf-8 -*-
# from odoo import http


# class CustomEmail(http.Controller):
#     @http.route('/custom_email/custom_email', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/custom_email/custom_email/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('custom_email.listing', {
#             'root': '/custom_email/custom_email',
#             'objects': http.request.env['custom_email.custom_email'].search([]),
#         })

#     @http.route('/custom_email/custom_email/objects/<model("custom_email.custom_email"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('custom_email.object', {
#             'object': obj
#         })

