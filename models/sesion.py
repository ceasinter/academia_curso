# -*- coding: utf-8 -*-
from odoo import api, fields, models, Command
from odoo.exceptions import ValidationError

class AcademiaSesion(models.Model):
    _name = 'academia.sesion'
    _description = 'Sesión de Curso'

    name = fields.Char(string='Nombre de la Sesión', required=True)
    fecha_inicio = fields.Date(string='Fecha de Inicio', default=fields.Date.today)
    duracion = fields.Float(string='Duración (días)', digits=(6, 2))
    asientos = fields.Integer(string='Número de Asientos', default=10)
    state = fields.Selection([
        ('borrador', 'Borrador'),
        ('confirmada', 'Confirmada'),
        ('finalizada', 'Finalizada'),
        ('cancelada', 'Cancelada'),
    ], string='Estado', default='borrador', required=True, tracking=True)

    # RELACIÓN MANY2ONE: Muchas sesiones pertenecen a un Curso
    curso_id = fields.Many2one(
        comodel_name='academia.curso',
        string='Curso',
        required=True,
        ondelete='cascade'
    )

    # RELACIÓN MANY2ONE: Un instructor (usamos el modelo nativo de contactos de Odoo)
    instructor_id = fields.Many2one(
        comodel_name='res.partner',        
        string='Instructor',
        domain=[('es_instructor', '=', True)]  # <-- Solo muestra contactos que sean instructores
    )

    # RELACIÓN MANY2MANY: Muchos alumnos pueden asistir a muchas sesiones
    alumno_ids = fields.Many2many(
        comodel_name='res.partner',
        string='Alumnos Inscritos'
    )

    # CAMPO CALCULADO: Porcentaje de asientos ocupados
    porcentaje_ocupacion = fields.Float(
        string='Ocupación (%)',
        compute='_compute_porcentaje_ocupacion',
        store=True
    )

    # Relación con las órdenes de venta generadas
    sale_order_ids = fields.One2many(
        comodel_name='sale.order',
        inverse_name='sesion_id',
        string='Cotizaciones'
    )
    sale_order_count = fields.Integer(
        string='Total Cotizaciones',
        compute='_compute_sale_order_count'
    )

    @api.depends('asientos', 'alumno_ids')
    def _compute_porcentaje_ocupacion(self):
        for record in self:
            if not record.asientos:
                record.porcentaje_ocupacion = 0.0
            else:
                record.porcentaje_ocupacion = (len(record.alumno_ids) / record.asientos) * 100.0

    # VALIDACIÓN DE NEGOCIO: El instructor no puede ser alumno en su misma sesión
    @api.constrains('instructor_id', 'alumno_ids')
    def _check_instructor_not_in_alumnos(self):
        for record in self:
            if record.instructor_id and record.instructor_id in record.alumno_ids:
                raise ValidationError("El instructor de la sesión no puede estar inscrito como alumno.")

    # Métodos que serán llamados por los botones de la vista Sesión:
    def action_confirmar(self):
        for record in self:
            record.state = 'confirmada'

    def action_finalizar(self):
        for record in self:
            record.state = 'finalizada'

    def action_borrador(self):
        for record in self:
            record.state = 'borrador'

    def action_cancelar(self):
        for record in self:
            record.state = 'cancelada'

    @api.constrains('asientos', 'alumno_ids')
    def _check_asientos_disponibles(self):
        for record in self:
            if record.asientos < 0:
                raise ValidationError("El número de asientos no puede ser negativo.")
            if len(record.alumno_ids) > record.asientos:
                raise ValidationError(
                    f"No hay suficientes asientos disponibles.\n"
                    f"Capacidad Máxima.: {record.asientos} Asientos\n"
                    f"Alumnos Inscritos.: {len(record.alumno_ids)} Alumnos."
                )

    @api.model
    def _cron_finalizar_sesiones_vencidas(self):
        hoy = fields.Date.today()
        sesiones_vencidas = self.search([
            ('state', '=', 'confirmada'),
            ('fecha_inicio', '<', hoy),
        ])
        if sesiones_vencidas:
            sesiones_vencidas.action_finalizar()

    @api.depends('sale_order_ids')
    def _compute_sale_order_count(self):
        for record in self:
            record.sale_order_count = len(record.sale_order_ids)

    def action_generar_cotizaciones(self):
        self.ensure_one()
        if not self.curso_id.product_id:
            raise ValidationError("El curso asociado debe tener un 'Producto de Facturación' configurado antes de generar cotizaciones.")
        if not self.alumno_ids:
            raise ValidationError("No hay alumnos inscritos en esta sesión.")

        # Evitar duplicar cotizaciones para alumnos que ya tienen una en esta sesión
        alumnos_ya_cotizados = self.sale_order_ids.mapped('partner_id')
        alumnos_pendientes = self.alumno_ids - alumnos_ya_cotizados

        if not alumnos_pendientes:
            raise ValidationError("Todos los alumnos inscritos ya tienen una cotización generada para esta sesión.")

        vals_list = []
        for alumno in alumnos_pendientes:
            vals_list.append({
                'partner_id': alumno.id,
                'sesion_id': self.id,
                'order_line': [
                    Command.create({
                        'product_id': self.curso_id.product_id.id,
                        'product_uom_qty': 1.0,
                        'price_unit': self.curso_id.precio,
                    })
                ],
            })

        self.env['sale.order'].create(vals_list)
        return self.action_ver_cotizaciones()

    def action_ver_cotizaciones(self):
        self.ensure_one()
        return {
            'name': f'Cotizaciones - {self.name}',
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order',
            'view_mode': 'list,form',
            'domain': [('sesion_id', '=', self.id)],
            'context': {'default_sesion_id': self.id},
        }