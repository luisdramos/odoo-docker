from odoo import models, fields, api

class CustomTask(models.Model):
    _name = 'custom.task'
    _description = 'Tarea Personalizada'

    name = fields.Char(string='Título', required=True)
    due_date = fields.Date(string='Fecha Vencimiento')
    is_done = fields.Boolean(string='Completada')
    priority = fields.Selection([
        ('low', 'Baja'),
        ('medium', 'Media'),
        ('high', 'Alta')], string='Prioridad')