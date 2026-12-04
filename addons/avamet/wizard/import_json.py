import base64
import json

from odoo import models, fields
from odoo.exceptions import UserError


class ImportAvametJSON(models.TransientModel):
    _name = 'avamet.import.json'
    _description = 'Importar datos JSON de AVAMET'

    archivo = fields.Binary(string='Archivo JSON', required=True)
    nombre_archivo = fields.Char(string='Nombre del archivo')

    def action_importar(self):
        if not self.archivo:
            raise UserError("Selecciona un archivo JSON.")

        try:
            contenido = base64.b64decode(self.archivo)
            datos = json.loads(contenido.decode('utf-8'))
        except Exception:
            raise UserError("El archivo JSON no es válido.")

        if isinstance(datos, dict) and 'hits' in datos:
            registros = datos['hits'].get('hits', [])
            registros = [r.get('_source', r) for r in registros]
        elif isinstance(datos, list):
            registros = datos
        else:
            raise UserError("La estructura del JSON no es reconocida.")

        modelo = self.env['avamet.registro']
        campos = modelo._fields
        importados = 0

        for registro in registros:
            if not isinstance(registro, dict):
                continue

            valores = {}
            for clave, valor in registro.items():
                if clave in campos and campos[clave].type not in ('binary', 'many2many', 'one2many', 'many2one'):
                    if valor is not None:
                        valores[clave] = valor

            if valores:
                modelo.create(valores)
                importados += 1

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Importación finalizada',
                'message': f'{importados} registros importados.',
                'type': 'success',
                'sticky': True,
            }
        }
