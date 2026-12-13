from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError


class PrestamoEquipo(models.Model):
    _name = "prestamo.equipo"
    _description = "Equipo para préstamo"
    _rec_name = "name"

    name = fields.Char(string="Nombre", required=True)
    codigo = fields.Char(string="Código de inventario", required=True, copy=False)
    categoria = fields.Selection(
        [
            ("laptop", "Laptop"),
            ("proyector", "Proyector"),
            ("audio", "Audio"),
            ("laboratorio", "Laboratorio"),
        ],
        string="Categoría",
        required=True,
        default="laptop",
    )
    estado = fields.Selection(
        [
            ("disponible", "Disponible"),
            ("prestado", "Prestado"),
            ("mantenimiento", "En mantenimiento"),
        ],
        string="Estado",
        required=True,
        default="disponible",
    )
    notas = fields.Text(string="Notas")
    active = fields.Boolean(string="Activo", default=True)
    veces_prestado = fields.Integer(string="Veces prestado", compute="_compute_veces_prestado")

    _codigo_unico = models.Constraint(
        "UNIQUE(codigo)", "El código del equipo debe ser único."
    )

    @api.constrains("codigo")
    def _check_codigo_unico(self):
        for equipo in self:
            if equipo.codigo and self.search_count([
                ("codigo", "=", equipo.codigo), ("id", "!=", equipo.id),
            ]):
                raise ValidationError("El código del equipo debe ser único.")

    def _compute_veces_prestado(self):
        linea = self.env["prestamo.linea"]
        for equipo in self:
            equipo.veces_prestado = linea.search_count(
                [("equipo_id", "=", equipo.id), ("prestamo_id.state", "in", ["prestado", "devuelto", "atrasado"])]
            )

    def action_mantenimiento(self):
        for equipo in self:
            if equipo.estado == "prestado":
                raise UserError("No se puede enviar a mantenimiento un equipo prestado.")
            equipo.estado = "mantenimiento"

    def action_disponible(self):
        for equipo in self:
            if equipo.estado == "prestado":
                raise UserError("Un equipo prestado debe devolverse desde su préstamo.")
            equipo.estado = "disponible"
