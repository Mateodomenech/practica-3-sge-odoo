{
    'name': 'Sistema de Matriculació d\'Alumnes',
    'summary': 'Gestió de cursos, alumnes i inscripcions',
    'description': 'Mòdul per gestionar la matriculació d alumnes en cursos.',
    'version': '1.0.0',
    'category': 'Education',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
    'installable': True,
    'application': True,
}
