# -*- coding: utf-8 -*-
from odoo import api, fields, models

class InscripcionWizard(models.TransientModel):
    _name = 'academia.inscripcion.wizard'
    _description = 'Asistente de Inscripción de Alumnos'

    # Toma automáticamente la sesión desde donde el usuario abrió el wizard
    def _default_sesion(self):
        return self.env['academia.sesion'].browse(self._context.get('active_id'))

    sesion_id = fields.Many2one(
        comodel_name='academia.sesion',
        string='Sesión',
        required=True,
        default=_default_sesion
    )
    alumno_ids = fields.Many2many(
        comodel_name='res.partner',
        string='Alumnos a Inscribir',
        required=True
    )

    def action_inscribir_alumnos(self):
        # El operador |= (unión de conjuntos en el ORM) agrega los alumnos nuevos sin borrar los existentes
        self.sesion_id.alumno_ids |= self.alumno_ids
        return {'type': 'ir.actions.act_window_close'}
