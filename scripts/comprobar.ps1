$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$module = Join-Path $root "prestamo_unicah"
$files = @(
    "__init__.py", "__manifest__.py", "models/__init__.py",
    "models/prestamo_equipo.py", "models/prestamo_prestamo.py",
    "models/prestamo_linea.py", "models/res_partner.py",
    "security/ir.access.csv", "data/prestamo_equipo_data.xml",
    "views/prestamo_equipo_views.xml", "views/prestamo_views.xml",
    "views/res_partner_views.xml"
)
foreach ($f in $files) {
    $full = Join-Path $module $f
    if (-not (Test-Path $full)) { throw "Falta: $f" }
    Write-Host "OK $f"
}
$bytes = [System.IO.File]::ReadAllBytes((Join-Path $module "__manifest__.py"))
if ($bytes.Length -ge 3 -and $bytes[0] -eq 239 -and $bytes[1] -eq 187 -and $bytes[2] -eq 191) {
    throw "El manifiesto tiene BOM; guardalo como UTF-8 sin BOM."
}
Write-Host "Estructura correcta. Pendiente prueba en Odoo 20."
