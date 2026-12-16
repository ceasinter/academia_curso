# Gestión de Academia de Cursos - Odoo 19

Módulo personalizado desarrollado para **Odoo 19** como proyecto integral de consultoría técnica.

## Funcionalidades Principales
* **Gestión de Cursos y Sesiones:** Modelos relacionales (`Many2one`, `One2many`, `Many2many`) y cálculo dinámico de ocupación con barra de progreso.
* **Reglas de Negocio (`@api.constrains`):** Bloqueo automático si el instructor intenta inscribirse como alumno o si se excede la capacidad máxima de asientos.
* **Herencia de Contactos (`res.partner`):** Extensión mediante `_inherit` y vistas `xpath` para identificar instructores y filtrar asignaciones mediante `domain`.
* **Flujo de Estados y Wizards:** Máquina de estados (`Borrador` -> `Confirmada` -> `Finalizada`) y asistente transitorio (`TransientModel`) para inscripción masiva de alumnos.
* **Reportes PDF QWeb:** Generación de lista de asistencia imprimible con formato corporativo.
* **API REST & Automatización:** Endpoint público JSON (`/api/academia/cursos`) y tarea programada (`ir.cron`) para cierre automático de sesiones vencidas.


# academia_curso
