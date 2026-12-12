from django.contrib import admin
from .models import Desarrollador, Proyecto, Sprint, Tarea


@admin.register(Desarrollador)
class DesarrolladorAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "correo")
    search_fields = ("nombre", "correo")


@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "fecha_creacion")
    search_fields = ("nombre",)


@admin.register(Sprint)
class SprintAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "nombre",
        "proyecto",
        "fecha_inicio",
        "fecha_fin"
    )

    list_filter = ("proyecto",)
    search_fields = ("nombre",)


@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "titulo",
        "sprint",
        "desarrollador",
        "estado",
        "prioridad"
    )

    list_filter = (
        "estado",
        "prioridad",
        "sprint"
    )

    search_fields = ("titulo", "descripcion")