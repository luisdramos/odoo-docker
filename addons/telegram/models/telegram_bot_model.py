from odoo import models, fields

class TelegramBot(models.Model):
    _name = 'telegram.bot'
    _description = 'Modelo para el Bot'

    chat_id = fields.Char(string='Chat ID', required=True)
    message = fields.Text(string='Mensaje', required=True)
