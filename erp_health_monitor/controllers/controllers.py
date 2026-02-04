from odoo import http
from odoo.http import request

class HealthAPI(http.Controller):

    @http.route('/health/metrics', type='http', auth='user')
    def health_metrics(self):
        return request.env['health.metrics'].sudo().get_metrics()