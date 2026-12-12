from rest_framework import serializers
from .models import Desarrollador, Proyecto, Sprint, Tarea


class DesarrolladorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Desarrollador
        fields = "__all__"


class ProyectoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proyecto
        fields = "__all__"


class SprintSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sprint
        fields = "__all__"


class TareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarea
        fields = "__all__"