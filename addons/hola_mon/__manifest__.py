{
    'name': 'Hola Món',
    'summary': 'Mòdul de prova amb els tipus bàsics de camps d’Odoo',
    'description': 'Pràctica de creació d’un mòdul per a Odoo 19.',
    'version': '1.0.0',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
    'installable': True,
    'application': True,
}
