# -*- coding: utf-8 -*-
from odoo import api,fields,models

class AcademiaCurso(models.Model):
    _name = 'academia.curso'
    _description = 'Curso Academia Odoo 19'

    name = fields.Char(string='Nombre del Curso', required=True)
    descripcion = fields.Text(string='Descripción')
    precio = fields.Float(string='Precio', default=0.0)
    activo = fields.Boolean(string='Activo', default=True)
    nivel = fields.Selection([
        ('basico', 'Básico'),
        ('intermedio', 'Intermedio'),
        ('avanzado', 'Avanzado'),
    ], string='Nivel', default='basico')

    sesion_ids = fields.One2many(
        comodel_name='academia.sesion',
        inverse_name='curso_id',
        string='Sesiones'
    )

    product_id = fields.Many2one(
        comodel_name='product.product',
        string='Producto de Facturación',
        domain=[('type', '=', 'service')],
        help="Producto tipo servicio que se usará al generar cotizaciones para este curso."
    )
    