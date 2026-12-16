# -*- coding: utf-8 -*-
from odoo import fields, models

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    sesion_id = fields.Many2one(
        comodel_name='academia.sesion',
        string='Sesión de Academia',
        readonly=True
    )
