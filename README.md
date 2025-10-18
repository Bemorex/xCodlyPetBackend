# Codly Pet Backend - API REST para Gestión de Mascotas

<div align="center">
  <img src="https://codly.pet/brand/logo.svg" alt="Codly Pet" width="350">
</div>

## 📋 Tabla de Contenidos

- [Información del Proyecto](#información-del-proyecto)
- [Resumen Ejecutivo](#resumen-ejecutivo)
- [Arquitectura Técnica del Backend](#arquitectura-técnica-del-backend)
- [Stack Tecnológico](#stack-tecnológico)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Modelos de Datos](#modelos-de-datos)
- [Endpoints de la API](#endpoints-de-la-api)
- [Características Principales](#características-principales)
- [Seguridad y Autenticación](#seguridad-y-autenticación)
- [Base de Datos](#base-de-datos)
- [Guía de Instalación](#guía-de-instalación)
- [Configuración de Entorno](#configuración-de-entorno)
- [Migraciones de Base de Datos](#migraciones-de-base-de-datos)
- [Testing y Desarrollo](#testing-y-desarrollo)
- [Despliegue en Producción](#despliegue-en-producción)

## 👥 Información del Proyecto

### Autores

- **David Morales Vega**
- **Andrea Megan Lafuente Rocha**

### Datos del Concurso

- **Organizador**: CITI (Centro de Investigación en Tecnología e Innovación)
- **Licencia**: Software Libre (MIT)

---

## 🎯 Resumen Ejecutivo

**Codly Pet Backend** es la API REST que impulsa la plataforma de registro, búsqueda y reporte de mascotas perdidas y encontradas. Construida con **FastAPI**, **PostgreSQL** y **SQLAlchemy**, proporciona una arquitectura robusta, escalable y de alto rendimiento para gestionar toda la lógica de negocio de la aplicación.

---

## 🏗️ Arquitectura Técnica del Backend

La aplicación backend está construida siguiendo una arquitectura en capas que separa claramente las responsabilidades:

- **Capa de Presentación (Routers)**: Maneja las solicitudes HTTP, validación de entrada, y respuestas HTTP. Define los endpoints de la API.

- **Capa de Lógica de Negocio (Services)**: Contiene toda la lógica de negocio, reglas de validación complejas, coordinación de operaciones entre modelos, y procesamiento de datos.

- **Capa de Acceso a Datos (Models + SQLAlchemy)**: Interacción con la base de datos PostgreSQL a través del ORM SQLAlchemy. Maneja queries, transacciones ACID, y relaciones entre entidades.

- **Capa de Esquemas (Schemas Pydantic)**: Validación automática y serialización de datos de entrada y salida. Define contratos de la API.

- **Capa de Autenticación (Auth)**: Sistema JWT para autenticación stateless, hashing de contraseñas con bcrypt, y verificación de tokens.

**Flujo de datos típico:**
Cliente HTTP → Router (validación) → Service (lógica de negocio) → Model/ORM (acceso a datos) → PostgreSQL → Response

---

## 🔧 Stack Tecnológico

| Categoría              | Tecnología       | Versión | Justificación Estratégica                                                                                                                                               |
| ---------------------- | ---------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Framework              | FastAPI          | 0.119.0 | Framework Python moderno y de alto rendimiento basado en estándares ASGI. Documentación automática con OpenAPI/Swagger, validación de datos con Pydantic, async nativo. |
| Servidor ASGI          | Uvicorn          | 0.37.0  | Servidor ASGI ultra-rápido para Python, con soporte para WebSockets y HTTP/2. Rendimiento comparable a Node.js.                                                         |
| ORM                    | SQLAlchemy       | 2.0.44  | ORM más maduro y potente de Python. Soporta relaciones complejas, lazy loading, eager loading, y transacciones ACID.                                                    |
| Base de Datos          | PostgreSQL       | 14+     | Base de datos relacional open-source más avanzada. Soporte ACID completo, índices avanzados, JSON nativo, full-text search, extensiones geoespaciales (PostGIS).        |
| Driver PostgreSQL      | psycopg2-binary  | 2.9.11  | Adaptador PostgreSQL más popular y estable para Python. Alto rendimiento en operaciones de lectura/escritura.                                                           |
| Migraciones            | Alembic          | 1.17.0  | Sistema de control de versiones para esquemas de base de datos. Permite rollback, migrations automáticas, y control de cambios de esquema.                              |
| Autenticación          | python-jose      | 3.5.0   | Implementación de JWT (JSON Web Tokens) para autenticación stateless. Tokens seguros con algoritmos RS256/HS256.                                                        |
| Hash de Contraseñas    | passlib          | 1.7.4   | Librería robusta para hashing de contraseñas con bcrypt. Protección contra rainbow tables y ataques de fuerza bruta.                                                    |
| Subida de Archivos     | python-multipart | 0.0.20  | Soporte para multipart/form-data, necesario para upload de imágenes.                                                                                                    |
| Variables de Entorno   | python-dotenv    | 1.1.1   | Gestión segura de variables de entorno desde archivos .env. Separación de configuración del código.                                                                     |
| Validación de Email    | email-validator  | 2.3.0   | Validación robusta de direcciones de email según RFC 5322.                                                                                                              |
| Cliente HTTP           | requests         | 2.32.5  | Cliente HTTP para integraciones con servicios externos (geocoding, notificaciones).                                                                                     |
| Procesamiento Imágenes | Pillow           | 11.3.0  | Librería poderosa para manipulación de imágenes. Redimensionamiento, compresión, conversión de formatos, generación de thumbnails.                                      |
| I/O Asíncrono          | aiofiles         | 25.1.0  | Operaciones de archivo asíncronas para no bloquear el event loop de FastAPI. Mejora rendimiento en uploads/downloads.                                                   |

---

## 📁 Estructura del Proyecto

```
xCodlyBackend/
├── alembic/                    # Sistema de migraciones de base de datos
│   ├── versions/              # Archivos de migración
│   └── env.py                 # Configuración de Alembic
├── auth/                      # Módulo de autenticación
│   └── auth_utils.py         # Utilidades JWT, hashing, verificación
├── models/                    # Modelos SQLAlchemy (Capa de Datos)
│   ├── __init__.py
│   ├── user.py               # Modelo de Usuario
│   ├── pet.py                # Modelo de Mascota
│   └── report.py             # Modelo de Reporte
├── routers/                   # Endpoints de la API (Capa de Presentación)
│   ├── __init__.py
│   ├── auth.py               # Endpoints de autenticación (/login, /register)
│   ├── users.py              # Endpoints de usuarios (/users)
│   ├── pets.py               # Endpoints de mascotas (/pets)
│   ├── reports.py            # Endpoints de reportes (/reports)
│   └── upload.py             # Endpoints de subida de archivos (/upload)
├── schemas/                   # Esquemas Pydantic (Validación y Serialización)
│   ├── __init__.py
│   ├── user.py               # Schemas de Usuario
│   ├── pet.py                # Schemas de Mascota
│   └── report.py             # Schemas de Reporte
├── services/                  # Lógica de Negocio (Capa de Servicio)
│   ├── __init__.py
│   ├── user_service.py       # Lógica de usuarios
│   ├── pet_service.py        # Lógica de mascotas
│   ├── report_service.py     # Lógica de reportes
│   └── upload_service.py     # Lógica de subida de archivos
├── uploads/                   # Directorio de archivos subidos (NO EN GIT)
│   ├── pets/                 # Imágenes de mascotas
│   └── reports/              # Imágenes de reportes
├── .env                       # Variables de entorno (NO EN GIT)
├── .gitignore                # Archivos ignorados por Git
├── alembic.ini               # Configuración de Alembic
├── database.py               # Configuración de base de datos
├── main.py                   # Punto de entrada de la aplicación
├── requirements.txt          # Dependencias de Python
└── README.md                 # Este archivo
```

---

## 📊 Modelos de Datos

La base de datos utiliza PostgreSQL con un esquema relacional que garantiza integridad referencial y soporte ACID completo. El sistema implementa tres entidades principales:

### Entidades Principales

**Usuario (`User`)**: Almacena información de los usuarios registrados en la plataforma. Incluye datos de perfil, credenciales de autenticación (password hasheado con bcrypt), y timestamps de auditoría. Tiene relaciones uno-a-muchos con mascotas y reportes.

**Mascota (`Pet`)**: Representa las mascotas registradas en el sistema. Almacena características físicas (tipo, raza, colores, tamaño), información de salud (esterilización, pedigree), imágenes (array JSON de URLs), y estado actual (en casa, perdida, encontrada, en adopción). Pertenece a un usuario y puede tener múltiples reportes asociados.

**Reporte (`Report`)**: Registra incidentes de mascotas perdidas o encontradas. Incluye información geográfica (latitud, longitud, dirección), descripción del incidente, fecha y hora, imágenes del lugar, y estado del reporte (activo, resuelto, cancelado). Está vinculado tanto a una mascota como al usuario que crea el reporte.

### Relaciones entre Entidades

- Un **Usuario** puede tener múltiples **Mascotas** (relación 1:N)
- Un **Usuario** puede crear múltiples **Reportes** (relación 1:N)
- Una **Mascota** puede tener múltiples **Reportes** (relación 1:N)
- Todas las relaciones implementan eliminación en cascada (`cascade="all, delete-orphan"`)

### Índices y Optimización

Los modelos incluyen índices estratégicos en campos frecuentemente consultados:

- `email` (único e indexado para login rápido)
- `pet.name`, `pet.type`, `pet.status` (búsquedas y filtros)
- `report.status`, `report.pet_id` (queries de reportes activos)

---

## 🚀 Endpoints de la API

### 🔐 Autenticación (`/api/auth`)

| Método | Endpoint         | Descripción                  | Auth Required |
| ------ | ---------------- | ---------------------------- | ------------- |
| POST   | `/auth/register` | Registrar nuevo usuario      | ❌            |
| POST   | `/auth/login`    | Iniciar sesión (obtener JWT) | ❌            |
| GET    | `/auth/me`       | Obtener usuario actual       | ✅            |

### 👥 Usuarios (`/api/users`)

| Método | Endpoint    | Descripción              | Auth Required |
| ------ | ----------- | ------------------------ | ------------- |
| GET    | `/users/me` | Obtener perfil propio    | ✅            |
| PUT    | `/users/me` | Actualizar perfil propio | ✅            |
| DELETE | `/users/me` | Eliminar cuenta propia   | ✅            |

### 🐾 Mascotas (`/api/pets`)

| Método | Endpoint                | Descripción                 | Auth Required |
| ------ | ----------------------- | --------------------------- | ------------- |
| GET    | `/pets`                 | Listar todas las mascotas   | ✅            |
| GET    | `/pets/my-pets`         | Listar mascotas del usuario | ✅            |
| GET    | `/pets/{pet_id}`        | Obtener detalle de mascota  | ✅            |
| POST   | `/pets`                 | Registrar nueva mascota     | ✅            |
| PUT    | `/pets/{pet_id}`        | Actualizar mascota          | ✅            |
| DELETE | `/pets/{pet_id}`        | Eliminar mascota            | ✅            |
| PATCH  | `/pets/{pet_id}/status` | Cambiar estado de mascota   | ✅            |

### 📍 Reportes (`/api/reports`)

| Método | Endpoint                      | Descripción                    | Auth Required |
| ------ | ----------------------------- | ------------------------------ | ------------- |
| GET    | `/reports`                    | Listar todos los reportes      | ✅            |
| GET    | `/reports/my-reports`         | Listar reportes del usuario    | ✅            |
| GET    | `/reports/pet/{pet_id}`       | Listar reportes de una mascota | ✅            |
| GET    | `/reports/{report_id}`        | Obtener detalle de reporte     | ✅            |
| POST   | `/reports`                    | Crear nuevo reporte            | ✅            |
| PUT    | `/reports/{report_id}`        | Actualizar reporte             | ✅            |
| DELETE | `/reports/{report_id}`        | Eliminar reporte               | ✅            |
| PATCH  | `/reports/{report_id}/status` | Cambiar estado de reporte      | ✅            |

### 📤 Subida de Archivos (`/api/upload`)

| Método | Endpoint                | Descripción             | Auth Required |
| ------ | ----------------------- | ----------------------- | ------------- |
| POST   | `/upload/pet-image`     | Subir imagen de mascota | ✅            |
| POST   | `/upload/report-image`  | Subir imagen de reporte | ✅            |
| POST   | `/upload/profile-image` | Subir imagen de perfil  | ✅            |
| DELETE | `/upload/{filename}`    | Eliminar archivo        | ✅            |

---

## ⭐ Características Principales

### 1. 🔐 Autenticación JWT Stateless

El sistema implementa autenticación sin estado usando JSON Web Tokens (JWT). Las contraseñas se hashean con bcrypt (12 rounds) antes de almacenarse en la base de datos, protegiendo contra rainbow tables y ataques de fuerza bruta.

Los tokens JWT tienen una expiración configurable (por defecto 7 días) y contienen el ID del usuario en el payload. Cada request autenticado debe incluir el token en el header `Authorization: Bearer <token>`.

El flujo de autenticación es el siguiente:

1. Usuario se registra con email, password y datos de perfil
2. Password se hashea con bcrypt antes de guardar en DB
3. Usuario hace login con email y password
4. Sistema verifica el password hash
5. Si es correcto, genera un JWT token y lo retorna
6. Cliente incluye el token en requests subsiguientes
7. Backend verifica y decodifica el token en cada request protegido

### 2. 📤 Sistema de Subida y Gestión de Imágenes

Sistema completo de manejo de archivos con las siguientes características:

- **Validación estricta**: Solo acepta JPEG, PNG y WEBP. Límite de 5MB por imagen.
- **Optimización automática**: Redimensiona imágenes grandes (máximo 1920x1080) manteniendo aspecto.
- **Compresión**: Reduce tamaño del archivo con calidad 85% (balance entre calidad y peso).
- **Organización**: Almacena en carpetas por tipo (pets/, reports/, profiles/).
- **Nombres únicos**: Genera UUIDs para evitar colisiones de nombres.
- **URLs públicas**: Retorna URLs accesibles para el frontend.

El procesamiento es asíncrono para no bloquear el servidor durante uploads grandes.

### 3. 🗄️ Migraciones Automáticas con Alembic

Sistema de control de versiones para el esquema de la base de datos que permite:

- **Migrations automáticas**: Detecta cambios en modelos SQLAlchemy y genera scripts de migración
- **Rollback seguro**: Permite revertir a versiones anteriores del esquema
- **Historial completo**: Mantiene registro de todos los cambios aplicados
- **Colaboración en equipo**: Cada desarrollador puede aplicar las mismas migraciones

Comandos principales:

- `alembic revision --autogenerate -m "descripción"`: Crear nueva migración
- `alembic upgrade head`: Aplicar migraciones pendientes
- `alembic downgrade -1`: Revertir última migración
- `alembic history`: Ver historial de cambios

### 4. 🔍 Filtros y Búsquedas Avanzadas

El sistema implementa queries complejas con SQLAlchemy que permiten:

- **Filtros múltiples**: Por tipo de mascota, estado, raza, colores
- **Búsqueda geográfica**: Reportes cercanos usando fórmula de Haversine
- **Ordenamiento**: Por fecha de creación, actualización, relevancia
- **Paginación**: Manejo eficiente de listas grandes con offset/limit
- **Joins optimizados**: Carga eager de relaciones para evitar N+1 queries

Ejemplo: Buscar mascotas perdidas de tipo perro en un radio de 5km de una ubicación.

### 5. 🛡️ Validación Robusta con Pydantic

Todos los datos de entrada y salida son validados automáticamente por Pydantic antes de llegar a la lógica de negocio. Esto incluye:

- **Validación de tipos**: Asegura que cada campo tenga el tipo correcto
- **Validación de rangos**: Peso entre 0-200kg, longitud de strings, etc.
- **Validación de formatos**: Emails válidos, URLs correctas, fechas futuras
- **Validación custom**: Reglas de negocio específicas (ej: fecha de nacimiento no puede ser futura)
- **Serialización automática**: Convierte modelos SQLAlchemy a JSON

Esto previene datos inválidos en la base de datos y proporciona mensajes de error claros al cliente.

---

## 🔐 Seguridad y Autenticación

### 🔒 Capas de Seguridad Implementadas

1. **HTTPS Only**: En producción, todas las comunicaciones están cifradas con TLS/SSL

2. **CORS Configurado**: Solo orígenes específicos (frontend de Angular) pueden acceder a la API

3. **JWT Tokens**: Autenticación stateless con tokens que expiran. No se almacenan sesiones en el servidor

4. **Password Hashing**: Bcrypt con 12 rounds. Imposible recuperar password original del hash

5. **SQL Injection Protection**: SQLAlchemy ORM previene inyecciones SQL automáticamente

6. **Input Validation**: Pydantic valida todos los inputs antes de procesarlos

7. **Rate Limiting**: Recomendado implementar con middleware para prevenir ataques DDoS

8. **Ownership Validation**: Los usuarios solo pueden modificar sus propios recursos (mascotas, reportes)

### Configuración de Seguridad

El archivo `.env` contiene configuraciones sensibles:

- `SECRET_KEY`: Clave para firmar JWT tokens (debe ser aleatoria y secreta)
- `DATABASE_URL`: Credenciales de base de datos
- `ALLOWED_ORIGINS`: Dominios permitidos para CORS

Estos valores **nunca** deben committearse a Git (están en `.gitignore`).

---

## 🗄️ Base de Datos

### 🐘 PostgreSQL - Configuración

PostgreSQL 14+ es la base de datos recomendada por sus capacidades avanzadas:

- Soporte ACID completo para transacciones confiables
- Índices avanzados (B-tree, Hash, GiST, GIN) para queries rápidas
- Tipos de datos JSON nativos para arrays flexibles
- Full-text search para búsquedas de texto
- Extensión PostGIS para queries geoespaciales avanzadas (opcional)

**Pasos de configuración:**

1. Instalar PostgreSQL 14+
2. Crear base de datos `codly_pet`
3. Crear usuario `codly_user` con contraseña segura
4. Otorgar todos los permisos al usuario sobre la base de datos
5. Configurar `DATABASE_URL` en archivo `.env`
6. Ejecutar migraciones de Alembic para crear tablas

### Índices Estratégicos

Los modelos incluyen índices en campos frecuentemente consultados para mejorar rendimiento:

- `users.email`: Índice único para login rápido
- `pets.name`, `pets.type`, `pets.status`: Índices para búsquedas y filtros
- `reports.status`, `reports.pet_id`: Índices para queries de reportes activos
- Foreign keys indexados automáticamente por PostgreSQL

---

## 🚀 Guía de Instalación

### 📋 Requisitos del Sistema

```bash
# Python 3.10 o superior
python --version  # Python 3.10+

# PostgreSQL 14 o superior
psql --version    # PostgreSQL 14+

# pip (gestor de paquetes Python)
pip --version     # pip 21+
```

### 🔧 Instalación Paso a Paso

#### 1. Clonar el Repositorio

```bash
git clone https://github.com/Bemorex/xCodlyBackend
cd xCodlyBackend
```

#### 2. Crear Entorno Virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Linux/macOS:
source venv/bin/activate

# En Windows:
venv\Scripts\activate
```

#### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

#### 4. Configurar Variables de Entorno

Crear archivo `.env` en la raíz del proyecto con las siguientes variables:

```env
DATABASE_URL=postgresql://codly_user:password@localhost:5432/codly_pet
SECRET_KEY=genera-una-clave-secreta-con-openssl-rand-hex-32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080
ALLOWED_ORIGINS=http://localhost:4200,https://codly.pet
```

#### 5. Configurar Base de Datos PostgreSQL

```sql
-- Conectar a PostgreSQL
sudo -u postgres psql

-- Crear base de datos
CREATE DATABASE codly_pet;

-- Crear usuario
CREATE USER codly_user WITH PASSWORD 'password_seguro';

-- Otorgar permisos
GRANT ALL PRIVILEGES ON DATABASE codly_pet TO codly_user;
```

#### 6. Aplicar Migraciones

```bash
alembic upgrade head
```

#### 7. Iniciar Servidor de Desarrollo

```bash
uvicorn main:app --reload --port 8001
```

El servidor estará disponible en `http://localhost:8001`

---

## ⚙️ Configuración de Entorno

### Variables de Entorno Completas

```env
# Base de datos
DATABASE_URL=postgresql://codly_user:password@localhost:5432/codly_pet

# JWT
SECRET_KEY=genera-una-clave-secreta-fuerte-con-openssl-rand-hex-32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080

# CORS
ALLOWED_ORIGINS=http://localhost:4200,http://localhost:8001,https://codly.pet

# Uploads
UPLOAD_DIR=uploads
MAX_FILE_SIZE=5242880
ALLOWED_IMAGE_TYPES=image/jpeg,image/png,image/webp

# Aplicación
APP_NAME=xCodly API
APP_VERSION=1.0.0
DEBUG=True
```

### Generar SECRET_KEY Seguro

```bash
openssl rand -hex 32
```

---

## 🔄 Migraciones de Base de Datos

### Comandos Principales

```bash
# Ver estado actual
alembic current

# Ver historial
alembic history --verbose

# Crear nueva migración automática
alembic revision --autogenerate -m "Descripción del cambio"

# Aplicar todas las migraciones pendientes
alembic upgrade head

# Revertir última migración
alembic downgrade -1

# Revertir todas las migraciones
alembic downgrade base
```

---

## 🧪 Testing y Desarrollo

### Ejecutar en Modo Desarrollo

```bash
# Con auto-reload (recomendado)
uvicorn main:app --reload --port 8001 --log-level debug
```

### Documentación Interactiva

FastAPI genera documentación automática en:

- **Swagger UI**: http://localhost:8001/docs (interfaz interactiva para probar endpoints)
- **ReDoc**: http://localhost:8001/redoc (documentación en formato ReDoc)
- **OpenAPI JSON**: http://localhost:8001/openapi.json (esquema OpenAPI)

### Testing con Swagger UI

1. Abrir http://localhost:8001/docs
2. Registrar usuario en `/auth/register`
3. Obtener token en `/auth/login`
4. Hacer clic en "Authorize" y pegar el token
5. Probar endpoints protegidos

---

## 🚀 Despliegue en Producción

### Preparación para Producción

Antes de desplegar, asegúrate de:

1. **Cambiar SECRET_KEY** a un valor aleatorio y secreto
2. **Configurar HTTPS** con certificados SSL (Let's Encrypt)
3. **Configurar CORS** solo para dominios de producción
4. **Deshabilitar DEBUG** (`DEBUG=False`)
5. **Configurar workers** según CPU disponibles
6. **Implementar Rate Limiting** con middleware
7. **Configurar Logging** apropiado para producción
8. **Realizar backups** automáticos de PostgreSQL

### Opciones de Despliegue

**Servidor Linux con Nginx:**

- Backend corre con Uvicorn + múltiples workers
- Nginx actúa como reverse proxy
- Systemd gestiona el proceso de backend
- SSL con Let's Encrypt (Certbot)

**Docker + Docker Compose:**

- Backend en contenedor Python
- PostgreSQL en contenedor separado
- Volúmenes para persistencia de datos y uploads
- Network interno para comunicación entre contenedores

Ambas opciones requieren configuración de firewall, monitoring, y backups regulares.

---

## 🏆 Conclusiones

### 💪 Fortalezas del Backend

- **Arquitectura Moderna**: FastAPI con Python 3.10+, async/await nativo para alto rendimiento
- **Seguridad Robusta**: JWT, bcrypt, validación automática, protección SQL injection
- **Escalabilidad**: PostgreSQL con índices optimizados, pooling de conexiones, queries eficientes
- **Mantenibilidad**: Código limpio, arquitectura en capas, documentación automática
- **Documentación**: OpenAPI/Swagger generado automáticamente, siempre actualizado
- **Control de Versiones**: Alembic para migraciones controladas de base de datos

### 🎯 Tecnologías Clave

| Tecnología | Beneficio Principal                     |
| ---------- | --------------------------------------- |
| FastAPI    | Alto rendimiento y desarrollo rápido    |
| PostgreSQL | Robustez, ACID, y capacidades avanzadas |
| SQLAlchemy | ORM potente con relaciones complejas    |
| Alembic    | Control de versiones de esquema de DB   |
| Pydantic   | Validación automática y serialización   |
| JWT        | Autenticación stateless y escalable     |
| Pillow     | Procesamiento profesional de imágenes   |

---

### 🐛 Reportar Bugs

Por favor, reporta cualquier bug en [GitHub Issues](https://github.com/Bemorex/xCodlyBackend/issues).

### 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el repositorio
2. Crea una branch (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Agregar nueva funcionalidad'`)
4. Push a la branch (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

---

**Desarrollado con ❤️ por Andrea Megan Lafuente Rocha y David Morales Vega**

- **Repositorio Frontend**: [GitHub - xCodlyFrontend](https://github.com/Bemorex/xCodlyPetFrontend)
- **Repositorio Backend**: [GitHub - xCodlyBackend](https://github.com/Bemorex/xCodlyPetBackend)
- **Demo en vivo**: https://codly.pet
