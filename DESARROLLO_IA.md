# Registro de Desarrollo con Apoyo de IA — RutaSur Fleet & Service API

Este documento registra el uso de herramientas de Inteligencia Artificial como apoyo durante el desarrollo, validación y documentación del proyecto **RutaSur Fleet & Service API** (`rutaSurAPI`).

## 1. Herramientas Utilizadas
- **Asistente de IA generativa (Gemini):** apoyo en la revisión de arquitectura Django/DRF, revisión de validaciones en serializers, orientación y configuración de pruebas en Postman y redacción de documentación técnica (`README.md` y `DESARROLLO_IA.md`).

## 2. Áreas de Apoyo y Decisiones Técnicas

### Modelado y Validaciones (`serializers.py`)
- Se revisaron y verificaron las validaciones a nivel de campo (`validate_<campo>`) y de objeto (`validate`) para asegurar el cumplimiento de las reglas de negocio del taller:
  - **Cliente:** formato de RUT válido (sin espacios y con guion verificador), normalización previa al guardado y correo único.
  - **Vehículo:** año comprendido entre `1960` y `2027`, y patente normalizada a mayúsculas con al menos 6 caracteres alfanuméricos.
  - **Orden de Trabajo:** `costo_total` estrictamente mayor a `0`, rechazo de categorías inactivas (`activa=False`) con código `400 Bad Request`, y exigencia de un diagnóstico de al menos 15 caracteres para cerrar una orden en estado `FINALIZADA`.

### Pruebas de API (Postman)
- La IA brindó orientación y apoyo en la configuración de la colección de pruebas en formato **Collection v2.1**, cubriendo:
  - Operaciones CRUD (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) exitosas (`200 OK`, `201 Created`, `204 No Content`) en los cuatro recursos (`/api/clientes/`, `/api/categorias/`, `/api/vehiculos/`, `/api/ordenes/`).
  - Pruebas de filtros en categorías (`?activo=true` y `?activo=false`).
  - Casos de error `400 Bad Request` para cada regla de validación.
  - Consultas a IDs inexistentes (`404 Not Found`).
- Se utilizó la estrategia de crear un registro temporal para probar `PUT`, `PATCH` y `DELETE` sin alterar los datos mínimos precargados (3 clientes, 3 categorías, 4 vehículos y 6 órdenes).
