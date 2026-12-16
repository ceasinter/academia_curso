# -*- coding: utf-8 -*-
import json
from odoo import http
from odoo.http import request

class AcademiaController(http.Controller):

    @http.route('/api/academia/cursos', type='http', auth='public', methods=['GET'], csrf=False)
    def get_cursos_activos(self, **kwargs):
        cursos = request.env['academia.curso'].sudo().search([('activo', '=', True)])

        resultado = []
        for curso in cursos:
            resultado.append({
                'id': curso.id,
                'nombre': curso.name,
                'nivel': curso.nivel,
                'precio': curso.precio,
                'total_sesiones': len(curso.sesion_ids),
            })

        return request.make_response(
            json.dumps({'status': 'ok', 'cursos': resultado}, ensure_ascii=False),
            headers=[('Content-Type', 'application/json')]
        )
