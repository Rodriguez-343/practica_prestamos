# Práctica de Préstamos UNICAH — Odoo 20

**Estudiante:** Edwin René Acosta Rodríguez  
**Número de cuenta:** 0101200504493  
**Asignatura:** Programación de Negocios

## Descripción

Módulo **prestamo_unicah** desarrollado para la guía práctica de Odoo 20. Incluye un catálogo de equipos, préstamos con varias líneas, flujo Borrador → Prestado → Devuelto, validaciones, registro en chatter, vista kanban, filtros y vinculación con Contactos. También incorpora los cuatro retos opcionales.

Este módulo es distinto de **unicah_prestamos** (trabajo anterior). No reemplaza el anterior ni debe instalarse con el mismo nombre técnico.

## Correcciones verificadas para Odoo 20

- La vista de búsqueda utiliza `<separator/>` en lugar de `<group expand="0" ...>`, que provocaba el error `Invalid view prestamo.prestamo.search definition` durante la instalación.
- La regla de unicidad del código utiliza `models.Constraint` y una validación Python en lugar de `_sql_constraints`, que Odoo 20 ya no procesa.
- Los archivos del módulo y el manifiesto se guardan como UTF-8 sin BOM.
- El proyecto **ya fue instalado una vez** en la base local `practica_prestamos` antes de estas últimas correcciones. Luego de reemplazar los archivos, es necesario ejecutar `-u prestamo_unicah` para aplicar la versión corregida.
- No se incluyen capturas de pruebas de interfaz de la versión final ni el historial de un commit por cada paso.

## Instalación

1. Copie la carpeta `prestamo_unicah` en una ruta incluida en `addons_path` del Odoo 20 instalado. Ejemplo de Windows: `C:\Genexus\practica_prestamos` (se agrega la carpeta **padre**, no la carpeta `prestamo_unicah`).
2. Reinicie Odoo y actualice la lista de aplicaciones en modo desarrollador.
3. Busque **Préstamo de equipo UNICAH** e instálelo. También puede usar `python odoo-bin -c odoo.conf -d practica_prestamos -u prestamo_unicah --without-demo --stop-after-init` con su configuración habitual.
4. Para actualizar cambios use `-u prestamo_unicah`, no `-i`.
5. Si prefiere Docker, monte la carpeta del módulo en `/mnt/extra-addons/prestamo_unicah`, incluya `/mnt/extra-addons` en `addons_path`, y actualice la base.

**Nota:** en Odoo 20 se emplea `security/ir.access.csv`; el manifiesto está guardado como **UTF-8 sin BOM**.

## Pruebas sugeridas

1. Abrir **Préstamos → Equipos** y verificar 4 equipos precargados. Crear `Micrófono 01` (`AUD-002`).
2. Abrir **Préstamos → Préstamos**, crear motivo `Clase de Redes`, seleccionar solicitante y fecha de devolución.
3. Agregar dos equipos distintos en la pestaña Equipos. Confirmar cantidad de equipos = 2 y días calculados.
4. Pulsar **Prestar**. Verificar estado, chatter y que ambos equipos pasen a Prestado; pulsar **Devolver** y verificar Disponibles.
5. Probar errores: fecha invertida, estudiante por 10 días, equipo duplicado, estudiante con 3 equipos, equipo en mantenimiento.
6. Comprobar filtros Activos/Atrasados, agrupaciones y pestaña Préstamos de Contactos.
7. Retos: Marcar atrasado, colores de lista, Veces prestado, mantenimiento.

## Respuestas

### Paso 1. Catálogo de equipos

**1. ¿Qué pasa si se desmarca Activo?** El equipo se archiva y normalmente deja de aparecer en las listas y búsquedas activas, pero conserva sus datos y referencias históricas. Es preferible a borrarlo porque mantiene la trazabilidad de préstamos anteriores.

**2. ¿Para qué sirve `copy=False` en `codigo`?** Evita copiar el código de inventario al duplicar un registro. El equipo nuevo debe recibir su propio código.

### Paso 2. Registro de préstamos

**1. ¿Para qué se usan `_name` y `_inherit` juntos?** `_name` define el modelo nuevo `prestamo.prestamo`; `_inherit = ["mail.thread"]` le incorpora las funciones de seguimiento y mensajes del chatter.

**2. ¿Qué hace `tracking=True`?** Registra los cambios del campo `state` en el historial del chatter cuando el valor cambia.

### Paso 3. Equipos del préstamo

**1. ¿Qué significan los parámetros de `One2many`?** En `fields.One2many("prestamo.linea", "prestamo_id")`, el primero indica el modelo relacionado que contiene las líneas y el segundo es el campo Many2one que apunta al préstamo.

**2. ¿Qué pasa con las líneas al borrar un préstamo?** Las líneas relacionadas se eliminan con el préstamo por `ondelete="cascade"` en `prestamo_id`, para evitar líneas huérfanas. En un sistema real conviene limitar el borrado de préstamos que ya fueron entregados.

### Paso 4. Flujo de estados

**1. ¿Por qué los métodos también validan el estado?** Ocultar un botón en la vista no impide llamadas desde API, scripts o procesos del servidor. La validación en Python asegura el flujo correcto independientemente de la interfaz.

**2. ¿Qué hace `prestamo.linea_ids.equipo_id.write(...)`?** Accede al conjunto de equipos relacionados con las líneas y actualiza todos en una operación de escritura del ORM, sin escribir un `for` por cada equipo.

### Paso 5. Reglas del préstamo

**1. ¿Por qué validar el equipo al prestar si existe un dominio?** El dominio solo filtra las opciones mostradas al seleccionar. Un equipo puede cambiar a Prestado o Mantenimiento antes de confirmar, o introducirse por otra vía; el método debe verificar el estado real antes de actuar.

**2. ¿Cuándo se ejecutan las validaciones?** `@api.constrains` se ejecuta durante operaciones de creación o escritura cuando intervienen sus campos declarados. La validación de `action_prestar` se realiza expresamente al pulsar Prestar.

### Paso 6. Contacto, kanban y búsqueda

**1. ¿Qué ocurre si se arrastra una tarjeta de kanban?** Si la vista y los permisos permiten la edición, puede cambiar el valor de agrupación (`estado`) del equipo. Eso no ejecuta los botones del flujo de préstamo; por ello la disponibilidad real debe validarse del lado del servidor.

**2. ¿Un `One2many` crea columna en `res_partner`?** No. Los registros se vinculan mediante la columna Many2one `partner_id` de `prestamo.prestamo`; el `One2many` es la relación inversa para mostrarlos desde el contacto.

## Entrega en GitHub

La guía solicita **un commit por cada paso**, además de un README con estas respuestas. El ZIP es una copia final del proyecto y **no acredita por sí solo los commits**. Para cumplir ese punto, suba el trabajo progresivamente en su repositorio y conserve el historial de cada paso.

Comandos básicos después de crear un repositorio público llamado `practica_prestamos`:

```powershell
git init
git add .
git commit -m "Proyecto completo de prestamos UNICAH"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/practica_prestamos.git
git push -u origin main
```

## Limitaciones y consideraciones

- No se ha probado contra una instancia Odoo 20 en ejecución desde este archivo ZIP; realizar la instalación y pruebas indicadas antes de entregar.
- Las operaciones de inventario concurrentes y las reglas avanzadas de seguridad pueden requerir ajustes adicionales para un entorno real.
- No se incluyen credenciales, configuraciones privadas ni datos de la base existente.
