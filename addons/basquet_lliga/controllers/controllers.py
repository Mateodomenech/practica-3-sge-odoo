# from odoo import http


# class BasquetLliga(http.Controller):
#     @http.route('/basquet_lliga/basquet_lliga', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/basquet_lliga/basquet_lliga/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('basquet_lliga.listing', {
#             'root': '/basquet_lliga/basquet_lliga',
#             'objects': http.request.env['basquet_lliga.basquet_lliga'].search([]),
#         })

#     @http.route('/basquet_lliga/basquet_lliga/objects/<model("basquet_lliga.basquet_lliga"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('basquet_lliga.object', {
#             'object': obj
#         })

