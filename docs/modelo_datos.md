# Modelo de datos de TaskflowWeb

TaskflowWeb utiliza una base de datos relacional SQLite gestionada mediante el ORM de Django.

## Entidades

### Desarrollador

Representa a una persona responsable de tareas.

Campos principales:

- id
- nombre
- correo

### Proyecto

Representa un proyecto de trabajo.

Campos principales:

- id
- nombre
- descripcion
- fecha_creacion

### Sprint

Representa una iteración de trabajo asociada a un proyecto.

Campos principales:

- id
- nombre
- proyecto
- fecha_inicio
- fecha_fin

### Tarea

Representa una unidad de trabajo.

Campos principales:

- id
- titulo
- descripcion
- sprint
- desarrollador
- estado
- prioridad
- fecha_creacion

## Relaciones

- Un proyecto puede tener varios sprints.
- Cada sprint pertenece a un proyecto.
- Un sprint puede contener varias tareas.
- Cada tarea pertenece a un sprint.
- Un desarrollador puede tener varias tareas asignadas.
- Una tarea puede permanecer sin desarrollador asignado.

## Diagrama de relaciones

```mermaid
erDiagram
    PROYECTO ||--o{ SPRINT : contiene
    SPRINT ||--o{ TAREA : agrupa
    DESARROLLADOR |o--o{ TAREA : asignado

    PROYECTO {
        int id PK
        string nombre
        text descripcion
        datetime fecha_creacion
    }

    SPRINT {
        int id PK
        string nombre
        int proyecto_id FK
        date fecha_inicio
        date fecha_fin
    }

    DESARROLLADOR {
        int id PK
        string nombre
        string correo
    }

    TAREA {
        int id PK
        string titulo
        text descripcion
        int sprint_id FK
        int desarrollador_id FK
        string estado
        string prioridad
        datetime fecha_creacion
    }
```

## Decisiones de diseño

Se utilizaron relaciones ForeignKey para evitar duplicidad de información.

Las tareas pueden existir sin desarrollador asignado mediante SET_NULL.

Los sprints pertenecen obligatoriamente a un proyecto y las tareas pertenecen obligatoriamente a un sprint.

Actualmente el sistema no implementa un estado formal de cierre de sprint. Esta funcionalidad se contempla como mejora futura.