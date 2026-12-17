# RutaSur Fleet & Service API

API RESTful desarrollada con Django y Django REST Framework (DRF) conectada a MySQL para la gestión de clientes, categorías de servicio, vehículos y órdenes de trabajo del centro automotriz y complejo logístico RutaSur Fleet & Service.

## Requisitos Previos

- Python 3.10 o superior
- MySQL Server (o MariaDB)
- Git
- Postman (opcional, para importar y ejecutar la colección de pruebas .json)

## Instalación y Configuración

Sigue estos pasos en orden para levantar el proyecto en local:

### 1. Importar la base de datos

Crea la base de datos en MySQL (si no existe) e importa el respaldo EVA4_API.sql incluido en el repositorio

### 2. Crear y activar el entorno virtual

En la carpeta raíz del proyecto (rutaSurAPI):

python3 -m venv venv

Activa el entorno virtual:
- Linux / macOS: source venv/bin/activate
- Windows (PowerShell): .\venv\Scripts\Activate.ps1

### 3. Instalar dependencias

Con el entorno virtual activo:

pip install -r requirements.txt

### 4. Crear y configurar el archivo .env

Crea tu archivo .env a partir de .env.example y rellénalo siguiendo el mismo esquema con tus datos reales (SECRET_KEY, DEBUG, nombre de la base de datos, usuario, contraseña, host y puerto de MySQL)

### 5. Ejecutar migraciones

Aplica las migraciones en la base de datos (ejecuta makemigrations solo si hace falta generar migraciones nuevas):

python manage.py makemigrations
python manage.py migrate

### 6. Iniciar el servidor

python manage.py runserver

La API quedará disponible en http://127.0.0.1:8000/.

## Endpoints Disponibles

Todas las rutas trabajan en formato JSON (Content-Type: application/json), terminan en barra diagonal (/) y soportan operaciones CRUD (GET, POST, PUT, PATCH, DELETE):

- /api/clientes/ — CRUD de clientes con validación de RUT y correo único.
- /api/categorias/ — CRUD de categorías de servicio, con filtro opcional ?activo=true o ?activo=false.
- /api/vehiculos/ — CRUD de vehículos asociados a un propietario (Cliente).
- /api/ordenes/ — CRUD de órdenes de trabajo vinculadas a vehículo y categoría con validaciones de negocio.

### Ejemplos de Payload (POST)

1. Cliente — POST /api/clientes/
{
    "rut": "16543210-8",
    "nombre": "Valentina Rojas",
    "correo": "valentina.rojas@example.com",
    "telefono": "+56977778888"
}

2. Categoría de Servicio — POST /api/categorias/
{
    "nombre": "Alineación y Balanceo",
    "descripcion": "Ajuste de geometría y balanceo de neumáticos en eje delantero y trasero.",
    "activo": true
}

3. Vehículo — POST /api/vehiculos/
{
    "patente": "WXYZ99",
    "marca": "Toyota",
    "modelo": "RAV4",
    "anio": 2023,
    "propietario": 1
}

4. Orden de Trabajo — POST /api/ordenes/
{
    "folio": "OT-010",
    "vehiculo": 1,
    "categoria": 1,
    "estado": "INGRESADA",
    "diagnostico": "Se solicita alineación por desgaste irregular en neumáticos delanteros.",
    "costo_total": 55000
}

## Pruebas con Postman

Importa la colección JSON incluida en el repositorio en Postman y, con el servidor corriendo en http://127.0.0.1:8000/, ejecuta las pruebas CRUD (200/201/204), filtros en categorías (?activo=true y ?activo=false), validaciones (400 Bad Request) y consultas a IDs inexistentes (404 Not Found).

## Validaciones Implementadas

- Cliente: formato de RUT válido (sin espacios y con guion verificador) y correo único.
- Vehículo: año entre 1960 y 2027; patente normalizada a mayúsculas con al menos 6 caracteres alfanuméricos.
- Orden de Trabajo: costo_total mayor a 0; rechazo si la categoría está inactiva; estado FINALIZADA exige diagnóstico de al menos 15 caracteres.
