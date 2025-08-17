{
    'name': 'Custom Tasks',
    'version': '17.0.1.0.0',
    'depends': ['base'],
    'application': True,  # ¡Esto lo hace visible en Apps!
    'data': [
        'views/task_views.xml',
        'security/ir.model.access.csv'
    ],
}