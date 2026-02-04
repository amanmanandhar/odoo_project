from odoo import fields, models

class TodoApp(models.Model):
    _name = 'todo.app'
    _description = 'Managing the todo client single page application'

    name = fields.Text(string='Task Name', required=True)
    is_done = fields.Boolean(default=False)