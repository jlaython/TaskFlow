from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from rest_framework import viewsets

from .models import (
    Desarrollador,
    Proyecto,
    Sprint,
    Tarea
)

from .serializers import (
    DesarrolladorSerializer,
    ProyectoSerializer,
    SprintSerializer,
    TareaSerializer
)

from .permissions import AuthenticatedDjangoModelPermissions

class DesarrolladorViewSet(viewsets.ModelViewSet):
    queryset = Desarrollador.objects.all()
    serializer_class = DesarrolladorSerializer
    permission_classes = [
        AuthenticatedDjangoModelPermissions
    ]

class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer
    permission_classes = [
        AuthenticatedDjangoModelPermissions
    ]

class SprintViewSet(viewsets.ModelViewSet):
    queryset = Sprint.objects.all()
    serializer_class = SprintSerializer
    permission_classes = [
        AuthenticatedDjangoModelPermissions
    ]

class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer
    permission_classes = [
        AuthenticatedDjangoModelPermissions
    ]

@login_required
def tablero(request):
    contexto = {
        "puede_crear": request.user.has_perm("tareas.add_tarea"),
        "puede_editar": request.user.has_perm("tareas.change_tarea"),
    }

    return render(
        request,
        "tareas/tablero.html",
        contexto
    )