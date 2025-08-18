{
    'name': 'Telegram Bot',
    'summary': 'Bot de Telegram para enviar mensajes directos',
    'license': 'LGPL-3',
    'category': 'Tools',
    'version': '0.1',        
    'depends': ['base'],    
    'data': [
        'data/telegram_bot_data.xml',
        'views/telegram_bot_views.xml',
        'security/ir.model.access.csv',                
    ],
    'controllers': [
        'controllers/telegram_bot_controller.py',
    ],
    'demo': [],
    'application': True,
    'installable':True
}
