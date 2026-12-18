# API REST de TaskflowWeb

La API se implementó mediante Django REST Framework.

## Recursos

| Recurso | Endpoint |
|---|---|
| Desarrolladores | `/api/desarrolladores/` |
| Proyectos | `/api/proyectos/` |
| Sprints | `/api/sprints/` |
| Tareas | `/api/tareas/` |

## Métodos HTTP

Cada recurso utiliza ModelViewSet.

| Método | Operación |
|---|---|
| GET | Consultar registros |
| POST | Crear registros |
| PUT | Actualizar completamente |
| PATCH | Actualizar parcialmente |
| DELETE | Eliminar registros |

## Ejemplo: consultar tareas

```http
GET /api/tareas/
```

## Ejemplo: crear tarea

```http
POST /api/tareas/
Content-Type: application/json
```

```json
{
  "titulo": "Documentar API REST",
  "descripcion": "Preparar documentación de endpoints",
  "sprint": 1,
  "estado": "PENDIENTE",
  "prioridad": "MEDIA"
}
```

## Ejemplo: actualizar estado

```http
PATCH /api/tareas/1/
Content-Type: application/json
```

```json
{
  "estado": "EN_PROGRESO"
}
```

## Autenticación

La API utiliza autenticación mediante sesiones de Django.

Las solicitudes requieren un usuario autenticado.

## Autorización

Los permisos se administran mediante los grupos:

- administrator
- contributor
- reader

El acceso depende de los permisos asignados a cada grupo.

## Respuestas HTTP

| Código | Significado |
|---|---|
| 200 | Operación correcta |
| 201 | Recurso creado |
| 204 | Recurso eliminado |
| 400 | Datos inválidos |
| 403 | Acceso denegado |
| 404 | Recurso inexistente |

## Seguridad

Las operaciones de escritura realizadas mediante sesiones requieren protección CSRF.

Las solicitudes desde el frontend incluyen el encabezado `X-CSRFToken`.

La API no debe exponerse públicamente sin completar la configuración de producción.