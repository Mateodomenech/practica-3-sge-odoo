from odoo import models, fields


class Heroi(models.Model):
    _name = 'rpg.heroi'
    _description = 'Heroi RPG'

    name = fields.Char(string="Nom del personatge", required=True)
    image = fields.Image(string="Imatge del personatge")
    data_creacio = fields.Date(string="Data de creació")
    classe_id = fields.Many2one('rpg.classe', string="Classe")
    habilitat_ids = fields.Many2many('rpg.habilitat', string="Habilitats")


class Personatge(models.Model):
    _name = 'rpg.personatge'
    _description = 'Personatge RPG'
    _order = 'nivell desc'

    name = fields.Char(string="Nom", required=True)
    image = fields.Image(string="Fotografia")
    nivell = fields.Integer(string="Nivell", default=1)
    vida = fields.Integer(string="Vida", default=100)
    mana = fields.Integer(string="Mana", default=100)
    experiencia = fields.Integer(string="Experiència", default=0)
    llegendari = fields.Boolean(string="Llegendari")
    state = fields.Selection([
        ('pendent', 'Pendent'),
        ('actiu', 'Actiu'),
        ('bloquejat', 'Bloquejat'),
    ], string="Estat", default='pendent')

    classe_id = fields.Many2one('rpg.classe', string="Classe")

    habilitat_ids = fields.One2many(
        'rpg.habilitat',
        'personatge_id',
        string="Habilitats"
    )

    habilitat_tag_ids = fields.Many2many(
        'rpg.habilitat',
        'rpg_personatge_habilitat_rel',
        'personatge_id',
        'habilitat_id',
        string="Habilitats disponibles"
    )

    missio_id = fields.Many2one(
        'rpg.missio',
        string="Missió activa",
        domain=[('state', '=', 'activa')]
    )

    missio_ids = fields.Many2many(
        'rpg.missio',
        'rpg_personatge_missio_rel',
        'personatge_id',
        'missio_id',
        string="Missions"
    )


class Classe(models.Model):
    _name = 'rpg.classe'
    _description = 'Classe RPG'

    name = fields.Char(string="Nom de la classe", required=True)
    descripcio = fields.Text(string="Descripció")


class Habilitat(models.Model):
    _name = 'rpg.habilitat'
    _description = 'Habilitat RPG'

    name = fields.Char(string="Nom de l'habilitat", required=True)
    descripcio = fields.Text(string="Descripció")
    personatge_id = fields.Many2one(
        'rpg.personatge',
        string="Personatge"
    )


class Missio(models.Model):
    _name = 'rpg.missio'
    _description = 'Missió RPG'

    name = fields.Char(string="Nom de la missió", required=True)
    descripcio = fields.Text(string="Descripció")
    progres = fields.Integer(string="Progrés", default=0)
    state = fields.Selection([
        ('activa', 'Activa'),
        ('completada', 'Completada'),
        ('cancel·lada', 'Cancel·lada'),
    ], string="Estat", default='activa')


class Avaluador(models.Model):
    _name = 'rpg.avaluador'
    _description = 'Avaluador RPG'

    nom_model = fields.Char(string="Nom del model")
    ext_id = fields.Char(string="ID extern")
    requisit = fields.Selection([
        ('img', 'Imatge'),
        ('ref', 'Referència'),
        ('dat', 'Data Calculada'),
        ('m2m', 'Relació Many2many'),
    ], string="Requisit")
