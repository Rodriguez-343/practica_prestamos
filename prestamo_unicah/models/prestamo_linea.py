from odoo import api, fields, models
from odoo.exceptions import ValidationError


class PrestamoLinea(models.Model):
    _name = "prestamo.linea"
    _description = "Equipo del préstamo"

    prestamo_id = fields.Many2one("prestamo.prestamo", string="Préstamo", required=True, ondelete="cascade")
    equipo_id = fields.Many2one(
        "prestamo.equipo", string="Equipo", required=True,
        domain="[('estado', '=', 'disponible')]",
    )
    categoria = fields.Selection(related="equipo_id.categoria", string="Categoría")
    observacion = fields.Char(string="Observación")

    @api.constrains("equipo_id", "prestamo_id")
    def _check_equipo_unico(self):
        for linea in self:
            if linea.prestamo_id and linea.equipo_id:
                otras = self.search_count([
                    ("prestamo_id", "=", linea.prestamo_id.id),
                    ("equipo_id", "=", linea.equipo_id.id),
                    ("id", "!=", linea.id),
                ])
                if otras:
                    raise ValidationError("Un equipo no puede repetirse en el mismo préstamo.")
