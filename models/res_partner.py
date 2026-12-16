# -*- coding: utf-8 -*-
from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    es_instructor = fields.Boolean(string='Es Instructor', default=False)
    sesion_instructor_ids = fields.One2many(
        comodel_name='academia.sesion',
        inverse_name='instructor_id',
        string='Sesiones que imparte'
    )
