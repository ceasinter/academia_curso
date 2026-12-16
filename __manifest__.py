# -*- coding: utf-8 -*-
{
    "name": "Gestión de Academias de Cursos",
    "version": "1.0",
    "category": "Educación",
    "summary": "Módulo para gestionar cursos, alumnos e instructores en una academia",
    "description": "Módulo de gestión de cursos en academía - Curso de Consultor Técnico Odoo",
    "author": 'Carlos Amaro',
    "depends": ["base", "web", "sale_management"],
    "data": [
    "security/ir.model.access.csv",
    'wizard/inscripcion_wizard_views.xml',
    "views/curso_views.xml",
    "views/sesion_views.xml",
    "views/res_partner_views.xml",
    'reports/sesion_report.xml',
    'data/ir_cron_data.xml'
    ],
    'assets': {
        'web.assets_web': [
            'academia_curso/static/src/components/badge_ocupacion/badge_ocupacion.js',
            'academia_curso/static/src/components/badge_ocupacion/badge_ocupacion.xml',
            'academia_curso/static/src/components/badge_ocupacion/badge_ocupacion.css',
        ],
    },

    "license": "LGPL-3",
    "installable": True,
    "auto_install": False,
    "application": True
}
