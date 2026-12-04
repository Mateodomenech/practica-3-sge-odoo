from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Curs(models.Model):
    _name = 'matricula.curs'
    _description = 'Curs'

    name = fields.Char(string="Nom del curs", required=True)
    data_inici = fields.Date(string="Data d'inici", required=True)
    data_fi = fields.Date(string="Data de fi", required=True)
    capacitat_maxima = fields.Integer(string="Capacitat màxima", required=True)
    edat_minima = fields.Integer(string="Edat mínima", required=True)

    inscripcio_ids = fields.One2many(
        'matricula.inscripcio',
        'curs_id',
        string="Inscripcions"
    )

    _capacitat_positiva = models.Constraint(
        'CHECK(capacitat_maxima > 0)',
        'La capacitat màxima ha de ser superior a zero.'
    )

    @api.constrains('data_inici', 'data_fi')
    def _check_dates(self):
        for record in self:
            if record.data_fi < record.data_inici:
                raise ValidationError(
                    "La data de fi no pot ser anterior a la data d'inici."
                )


class Alumne(models.Model):
    _name = 'matricula.alumne'
    _description = 'Alumne'

    name = fields.Char(string="Nom", required=True)
    nif = fields.Char(string="NIF", required=True)
    edat = fields.Integer(string="Edat", required=True)

    _nif_unic = models.Constraint(
        'UNIQUE(nif)',
        'El NIF ja existeix.'
    )

    _edat_positiva = models.Constraint(
        'CHECK(edat > 0)',
        'L edat ha de ser un número positiu.'
    )


class Inscripcio(models.Model):
    _name = 'matricula.inscripcio'
    _description = 'Inscripció'

    alumne_id = fields.Many2one(
        'matricula.alumne',
        string="Alumne",
        required=True
    )

    curs_id = fields.Many2one(
        'matricula.curs',
        string="Curs",
        required=True
    )

    data_inscripcio = fields.Date(
        string="Data d'inscripció",
        required=True
    )

    alumne_elegible_ids = fields.Many2many(
        'matricula.alumne',
        compute='_compute_alumne_elegible_ids',
        string="Alumnes elegibles"
    )

    @api.depends(
        'curs_id',
        'curs_id.edat_minima',
        'curs_id.inscripcio_ids.alumne_id',
        'curs_id.inscripcio_ids.alumne_id.edat'
    )
    def _compute_alumne_elegible_ids(self):
        for record in self:
            if record.curs_id:
                inscrits = record.curs_id.inscripcio_ids.mapped('alumne_id')
                alumnes = self.env['matricula.alumne'].search([
                    ('edat', '>=', record.curs_id.edat_minima),
                    ('id', 'not in', inscrits.ids)
                ])
                record.alumne_elegible_ids = alumnes
            else:
                record.alumne_elegible_ids = False

    @api.constrains('data_inscripcio', 'curs_id')
    def _check_data_inscripcio(self):
        for record in self:
            if record.curs_id and record.data_inscripcio:
                if not (
                    record.curs_id.data_inici
                    <= record.data_inscripcio
                    <= record.curs_id.data_fi
                ):
                    raise ValidationError(
                        "La data d'inscripció ha d'estar dins del període del curs."
                    )

    @api.constrains('alumne_id', 'curs_id')
    def _check_edat_alumne(self):
        for record in self:
            if record.alumne_id and record.curs_id:
                if record.alumne_id.edat < record.curs_id.edat_minima:
                    raise ValidationError(
                        "L'alumne no compleix l'edat mínima del curs."
                    )

    @api.constrains('curs_id')
    def _check_capacitat(self):
        for record in self:
            if record.curs_id:
                total = self.search_count([
                    ('curs_id', '=', record.curs_id.id)
                ])
                if total > record.curs_id.capacitat_maxima:
                    raise ValidationError(
                        "El curs ja ha arribat a la seva capacitat màxima."
                    )
