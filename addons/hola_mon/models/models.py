from odoo import models, fields


class HolaMon(models.Model):
    _name = 'hola.mon'
    _description = 'Hola Mon'

    name = fields.Char(string="Nom", required=True)
    edat = fields.Integer(string="Edat", default=18)
    descripcio = fields.Text(string="Descripció")
    preu = fields.Float(string="Preu", default=0.0)
    actiu = fields.Boolean(string="Actiu", default=True)
    data = fields.Date(string="Data")
    data_hora = fields.Datetime(string="Data i hora")
    contingut_html = fields.Html(string="Contingut HTML")
    fitxer = fields.Binary(string="Fitxer")
    imatge = fields.Image(
        string="Imatge",
        max_width=512,
        max_height=512
    )
    x_estat = fields.Selection(
        [
            ('nou', 'Nou'),
            ('proces', 'En procés'),
            ('finalitzat', 'Finalitzat'),
        ],
        string="Estat",
        required=True,
        default='nou'
    )
