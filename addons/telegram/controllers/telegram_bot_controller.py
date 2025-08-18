from odoo import http
from odoo.http import request
import requests

class TelegramBotController(http.Controller):

    @http.route('/send_message', type='json', auth='public', methods=['POST'], csrf=False)
    def send_message(self, chat_id, message):
        token = 'YOUR_TELEGRAM_BOT_TOKEN'
        url = f'https://api.telegram.org/bot{token}/sendMessage'
        payload = {
            'chat_id': chat_id,
            'text': message
        }
        response = requests.post(url, json=payload)
        return response.json()
