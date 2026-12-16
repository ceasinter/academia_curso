# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
from odoo.tests import tagged
from odoo.exceptions import ValidationError

@tagged('post_install', '-at_install')
class TestAcademiaSesion(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Creamos datos de prueba que usarán todos los tests de esta clase
        cls.curso = cls.env['academia.curso'].create({
            'name': 'Curso de Testing en Odoo 19',
            'precio': 10000.0,
            'nivel': 'avanzado',
        })
        cls.instructor = cls.env['res.partner'].create({
            'name': 'Instructor Test',
            'es_instructor': True,
        })
        cls.alumno_1 = cls.env['res.partner'].create({'name': 'Alumno 1'})
        cls.alumno_2 = cls.env['res.partner'].create({'name': 'Alumno 2'})
        cls.alumno_3 = cls.env['res.partner'].create({'name': 'Alumno 3'})

    def test_01_calculo_ocupacion(self):
        """Verifica que el porcentaje de ocupación se calcule correctamente."""
        sesion = self.env['academia.sesion'].create({
            'name': 'Sesión Prueba Ocupación',
            'curso_id': self.curso.id,
            'instructor_id': self.instructor.id,
            'asientos': 4,
            'alumno_ids': [(6, 0, [self.alumno_1.id, self.alumno_2.id])],
        })
        self.assertEqual(sesion.porcentaje_ocupacion, 50.0, "La ocupación debería ser 50%")

    def test_02_error_instructor_como_alumno(self):
        """Verifica que falle si el instructor intenta inscribirse como alumno."""
        with self.assertRaises(ValidationError):
            self.env['academia.sesion'].create({
                'name': 'Sesión Inválida Instructor',
                'curso_id': self.curso.id,
                'instructor_id': self.instructor.id,
                'asientos': 5,
                'alumno_ids': [(6, 0, [self.instructor.id])],
            })

    def test_03_error_exceso_asientos(self):
        """Verifica que falle si se inscriben más alumnos que los asientos disponibles."""
        with self.assertRaises(ValidationError):
            self.env['academia.sesion'].create({
                'name': 'Sesión Sobrecupo',
                'curso_id': self.curso.id,
                'instructor_id': self.instructor.id,
                'asientos': 2,
                'alumno_ids': [(6, 0, [self.alumno_1.id, self.alumno_2.id, self.alumno_3.id])],
            })
