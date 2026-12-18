from django.db import migrations

def crear_roles(apps, schema_editor):

    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")

    modelos = [
        "desarrollador",
        "proyecto",
        "sprint",
        "tarea",
    ]

    # Permisos de consulta para todos los roles.
    permisos_lectura = [
        f"view_{modelo}"
        for modelo in modelos
    ]

    # Administrator: control completo sobre los modelos.
    permisos_administrator = [
        f"{accion}_{modelo}"
        for modelo in modelos
        for accion in ["view", "add", "change", "delete"]
    ]

    # Contributor: consulta general y gestión de tareas.
    permisos_contributor = permisos_lectura + [
        "add_tarea",
        "change_tarea",
    ]

    # Reader: únicamente consulta.
    permisos_reader = permisos_lectura

    roles = {
        "administrator": permisos_administrator,
        "contributor": permisos_contributor,
        "reader": permisos_reader,
    }

    content_types = {}

    for modelo in modelos:
        content_type, _ = ContentType.objects.using(
            schema_editor.connection.alias
        ).get_or_create(
            app_label="tareas",
            model=modelo
        )

        content_types[modelo] = content_type

    for nombre_rol, permisos in roles.items():

        grupo, creado = Group.objects.using(
            schema_editor.connection.alias
        ).get_or_create(
            name=nombre_rol
        )

        permisos_asignados = []

        for nombre_permiso in permisos:

            modelo = nombre_permiso.split("_", 1)[1]

            permiso, _ = Permission.objects.using(
                schema_editor.connection.alias
            ).get_or_create(
                codename=nombre_permiso,
                content_type=content_types[modelo],
                defaults={
                    "name": nombre_permiso.replace("_", " ").capitalize()
                }
            )

            permisos_asignados.append(permiso)

        grupo.permissions.set(permisos_asignados)


class Migration(migrations.Migration):

    dependencies = [
        ("tareas", "0001_initial"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
    ]

    operations = [
        migrations.RunPython(
            crear_roles,
            migrations.RunPython.noop
        ),
    ]