# Gestión de Academia de Cursos - Odoo 19 (Prácticas de Programación de Módulos en Odoo 19)

Módulo personalizado desarrollado para **Odoo 19** que cubre el ciclo operativo y comercial de una institución educativa: planificación académica, control de cupos, asistencia, frontend reactivo en OWL e integración directa con Ventas.

## Arquitectura y Funcionalidades Técnicas

* **Modelado ORM y Relaciones:** Modelos `academia.curso` y `academia.sesion` vinculados mediante relaciones `Many2one`, `One2many` y `Many2many` con `res.partner` y `product.product`.
* **Integración con Ventas (`sale_management`):**
  * Extensión de `sale.order` mediante `_inherit` para vincular presupuestos con sesiones académicas.
  * Generación masiva y sin duplicados de cotizaciones por alumno inscrito utilizando creación en lote (`create(vals_list)`) y `Command.create()` para las líneas de pedido.
  * **Smart Button (`oe_button_box`):** Contador dinámico en la ficha de sesión para acceder directamente a las órdenes de venta asociadas.
* **Lógica de Negocio y Seguridad:** Cálculo automático de ocupación (`@api.depends`), validaciones de integridad (`@api.constrains`), flujo de estados (`Borrador` -> `Confirmada` -> `Finalizada` / `Cancelada`) y control de acceso mediante `ir.model.access.csv`.
* **Herencia de Vistas:** Extensión de formularios y búsquedas de contactos (`res.partner`) utilizando `XPath` y dominios dinámicos (`domain`).
* **Wizards (`TransientModel`):** Asistente modal (`target="new"`) para inscripción masiva de alumnos mediante operaciones de conjunto en el ORM.
* **Frontend Reactivo (OWL):** Widget personalizado `badge_ocupacion` desarrollado en JavaScript ES6 y XML que actualiza dinámicamente el color de la insignia según el porcentaje de ocupación.
* **Reportes, API y Automatización:** Hojas de asistencia en PDF con QWeb, endpoint JSON y tareas programadas (`ir.cron`) para cierre automático de sesiones vencidas.
