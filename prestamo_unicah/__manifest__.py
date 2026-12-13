{
    "name": "Préstamo de equipo UNICAH",
    "version": "20.0.1.0.0",
    "summary": "Control de equipos, préstamos y devoluciones universitarias",
    "category": "Services",
    "author": "Edwin René Acosta Rodríguez",
    "depends": ["mail"],
    "data": [
        "security/ir.access.csv",
        "data/prestamo_equipo_data.xml",
        "views/prestamo_equipo_views.xml",
        "views/prestamo_views.xml",
        "views/res_partner_views.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
