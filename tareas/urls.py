from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    DesarrolladorViewSet,
    ProyectoViewSet,
    SprintViewSet,
    TareaViewSet
)


router = DefaultRouter()

router.register(
    r"desarrolladores",
    DesarrolladorViewSet
)

router.register(
    r"proyectos",
    ProyectoViewSet
)

router.register(
    r"sprints",
    SprintViewSet
)

router.register(
    r"tareas",
    TareaViewSet
)


urlpatterns = [
    path("", include(router.urls)),
]