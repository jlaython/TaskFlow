# TaskflowWeb

Aplicación web para la gestión de proyectos y tareas, desarrollada con Python, Django y Django REST Framework.

El proyecto implementa una arquitectura basada en API REST, persistencia mediante SQLite, autenticación de usuarios y autorización basada en roles.

Incluye una interfaz web con un tablero Kanban que permite visualizar tareas, consultar indicadores de progreso y actualizar sus estados.

## 1. Tecnologías utilizadas

- Python 3.13
- Django 6.1
- Django REST Framework
- SQLite
- HTML5
- CSS3
- JavaScript
- Git
- python-dotenv

## 2. Funcionalidades implementadas

### Gestión de información

El sistema utiliza cuatro entidades principales:

- Desarrollador
- Proyecto
- Sprint
- Tarea

Las entidades se relacionan mediante claves foráneas utilizando el ORM de Django.

### API REST

Se implementaron operaciones CRUD mediante Django REST Framework.

Endpoints disponibles:

| Recurso | Endpoint |
|---------|----------|
| Desarrolladores | `/api/desarrolladores/` |
| Proyectos | `/api/proyectos/` |
| Sprints | `/api/sprints/` |
| Tareas | `/api/tareas/` |

La API utiliza serializers, ModelViewSets y DefaultRouter.

### Autenticación

Se implementó autenticación mediante sesiones de Django.

El sistema dispone de:

- Inicio de sesión.
- Cierre de sesión.
- Protección de vistas.
- Restricción de acceso a la API.

### Autorización

Se implementó autorización basada en grupos y permisos de Django.

Roles disponibles:

| Operación | administrator | contributor | reader |
|-----------|---------------|-------------|--------|
| Consultar información | Sí | Sí | Sí |
| Crear tareas | Sí | Sí | No |
| Modificar tareas | Sí | Sí | No |
| Eliminar tareas | Sí | No | No |
| Gestionar proyectos y sprints | Sí | No | No |

Los grupos y sus permisos se crean mediante una migración de datos.

### Tablero Kanban

La interfaz web permite:

- Visualizar tareas por estado.
- Consultar indicadores generales.
- Crear tareas.
- Actualizar el estado de las tareas.
- Restringir acciones según los permisos del usuario.

Estados disponibles:

- Pendiente
- En progreso
- Completada

La interfaz consume la API REST mediante JavaScript y fetch().

## 3. Instalación local

### Requisitos

- Python 3.13
- Git
- Visual Studio Code (opcional)

### Crear el entorno virtual

Desde la raíz del proyecto:

```powershell
py -3.13 -m venv .venv
```

Activar el entorno:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar dependencias

```powershell
python -m pip install -r requirements.txt
```

## 4. Configuración de variables de entorno

El proyecto utiliza python-dotenv para cargar variables de configuración.

Crear un archivo `.env` en la raíz del proyecto tomando como referencia `.env.example`.

Variables necesarias:

```dotenv
SECRET_KEY=
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

Generar una clave segura:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiar la clave generada en la variable SECRET_KEY del archivo `.env`.

El archivo `.env` está excluido del control de versiones mediante `.gitignore`.

No se deben publicar claves secretas ni credenciales.

## 5. Base de datos

El proyecto utiliza SQLite.

Ubicación:

```text
data/db.sqlite3
```

Antes de ejecutar las migraciones, comprobar que existe la carpeta `data`.

Si no existe:

```powershell
New-Item -ItemType 