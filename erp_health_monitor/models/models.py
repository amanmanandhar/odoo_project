# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class erp_health_monitor(models.Model):
#     _name = 'erp_health_monitor.erp_health_monitor'
#     _description = 'erp_health_monitor.erp_health_monitor'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

