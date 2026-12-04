{
    'name': 'AVAMET - Gestión Meteorológica',
    'version': '1.0',
    'category': 'Tools',
    'summary': 'Gestión de datos meteorológicos históricos de AVAMET',
    'description': '''
        Módulo para gestionar datos meteorológicos históricos,
        fotografías de webcams, resúmenes diarios e importaciones JSON.
    ''',
    'author': 'Mateo',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/registro_meteorologico_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
}
