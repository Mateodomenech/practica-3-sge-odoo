from odoo import models, fields


class BasquetEquip(models.Model):
    _name = 'basquet.equip'
    _description = 'Equip de bàsquet'

    name = fields.Char(string="Nom de l'equip", required=True)
    ciutat = fields.Char(string="Ciutat")

    jugador_ids = fields.One2many(
        'basquet.jugador',
        'equip_id',
        string="Jugadors"
    )

    estadi_id = fields.Many2one(
        'basquet.pavello',
        string="Pavelló principal",
        domain="[('ciutat', '=', ciutat)]"
    )

    equips_agermanats_ids = fields.Many2many(
        'basquet.equip',
        'basquet_equip_agermanats_rel',
        'equip_id',
        'equip_agermanat_id',
        string="Equips agermanats"
    )

    equips_rivals_ids = fields.Many2many(
        'basquet.equip',
        'basquet_equip_rivals_rel',
        'equip_id',
        'equip_rival_id',
        string="Equips rivals"
    )


class BasquetJugador(models.Model):
    _name = 'basquet.jugador'
    _description = 'Jugador de bàsquet'

    name = fields.Char(string="Nom del jugador", required=True)

    equip_id = fields.Many2one(
        'basquet.equip',
        string="Equip",
        domain="[('estadi_id', '!=', False)]"
    )

    estadi_nom = fields.Char(
        string="Nom del pavelló",
        related='equip_id.estadi_id.name',
        store=True
    )

    es_capita = fields.Boolean(string="És el capità", default=False)


class BasquetPavello(models.Model):
    _name = 'basquet.pavello'
    _description = 'Pavelló de bàsquet'

    name = fields.Char(string="Nom del pavelló", required=True)
    ciutat = fields.Char(string="Ciutat")
