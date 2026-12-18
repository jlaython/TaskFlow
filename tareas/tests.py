from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.test import TestCase

from rest_framework.test import APIClient

from .models import Desarrollador, Proyecto, Sprint, Tarea


class TaskflowAPITests(TestCase):

    @classmethod
    def setUpTestData(cls):

        cls.proyecto = Proyecto.objects.create(
            nombre="Proyecto de pruebas",
            descripcion="Validacion automatizada"
        )

        cls.sprint = Sprint.objects.create(
            nombre="Sprint de pruebas",
            proyecto=cls.proyecto,
            fecha_inicio=date.today(),
            fecha_fin=date.today() + timedelta(days=14)
        )

        cls.desarrollador = Desarrollador.objects.create(
            nombre="Desarrollador de pruebas",
            correo="desarrollador@example.com"
        )

        cls.tarea = Tarea.objects.create(
            titulo="Tarea inicial",
            descripcion="Prueba automatizada",
            sprint=cls.sprint,
            desarrollador=cls.desarrollador,
            estado=Tarea.Estado.PENDIENTE,
            prioridad=Tarea.Prioridad.MEDIA
        )

        User = get_user_model()

        cls.reader = User.objects.create_user(
            username="reader_test",
            password="PasswordTemporal123!"
        )

        cls.contributor = User.objects.create_user(
            username="contributor_test",
            password="PasswordTemporal123!"
        )

        cls.administrator = User.objects.create_user(
            username="administrator_test",
            password="PasswordTemporal123!"
        )

        content_type = ContentType.objects.get_for_model(Tarea)

        permisos = {
            "reader": [
                "view_tarea"
            ],
            "contributor": [
                "view_tarea",
                "add_tarea",
                "change_tarea"
            ],
            "administrator": [
                "view_tarea",
                "add_tarea",
                "change_tarea",
                "delete_tarea"
            ]
        }

        usuarios = {
            "reader": cls.reader,
            "contributor": cls.contributor,
            "administrator": cls.administrator
        }

        for nombre, codigos in permisos.items():

            grupo, _ = Group.objects.get_or_create(
                name=nombre
            )

            permisos_grupo = Permission.objects.filter(
                content_type=content_type,
                codename__in=codigos
            )

            grupo.permissions.set(permisos_grupo)

            usuarios[nombre].groups.add(grupo)

    def setUp(self):
        self.client = APIClient()

    def test_acceso_anonimo_denegado(self):

        respuesta = self.client.get("/api/tareas/")

        self.assertEqual(respuesta.status_code, 403)

    def test_reader_puede_consultar(self):

        self.client.force_authenticate(user=self.reader)

        respuesta = self.client.get("/api/tareas/")

        self.assertEqual(respuesta.status_code, 200)

    def test_reader_no_puede_crear(self):

        self.client.force_authenticate(user=self.reader)

        respuesta = self.client.post(
            "/api/tareas/",
            {
                "titulo": "Tarea no autorizada",
                "sprint": self.sprint.id
            },
            format="json"
        )

        self.assertEqual(respuesta.status_code, 403)

    def test_contributor_puede_crear(self):

        self.client.force_authenticate(user=self.contributor)

        respuesta = self.client.post(
            "/api/tareas/",
            {
                "titulo": "Nueva tarea",
                "sprint": self.sprint.id,
                "estado": "PENDIENTE",
                "prioridad": "MEDIA"
            },
            format="json"
        )

        self.assertEqual(respuesta.status_code, 201)

    def test_contributor_puede_modificar(self):

        self.client.force_authenticate(user=self.contributor)

        respuesta = self.client.patch(
            f"/api/tareas/{self.tarea.id}/",
            {
                "estado": "EN_PROGRESO"
            },
            format="json"
        )

        self.assertEqual(respuesta.status_code, 200)

        self.tarea.refresh_from_db()

        self.assertEqual(
            self.tarea.estado,
            Tarea.Estado.EN_PROGRESO
        )

    def test_contributor_no_puede_eliminar(self):

        self.client.force_authenticate(user=self.contributor)

        respuesta = self.client.delete(
            f"/api/tareas/{self.tarea.id}/"
        )

        self.assertEqual(respuesta.status_code, 403)

    def test_administrator_puede_eliminar(self):

        self.client.force_authenticate(user=self.administrator)

        respuesta = self.client.delete(
            f"/api/tareas/{self.tarea.id}/"
        )

        self.assertEqual(respuesta.status_code, 204)

        self.assertFalse(
            Tarea.objects.filter(
                id=self.tarea.id
            ).exists()
        )

    def test_estado_invalido_rechazado(self):

        self.client.force_authenticate(user=self.contributor)

        respuesta = self.client.patch(
            f"/api/tareas/{self.tarea.id}/",
            {
                "estado": "ESTADO_INEXISTENTE"
            },
            format="json"
        )

        self.assertEqual(respuesta.status_code, 400)

    def test_sprint_inexistente_rechazado(self):

        self.client.force_authenticate(user=self.contributor)

        respuesta = self.client.post(
            "/api/tareas/",
            {
                "titulo": "Tarea invalida",
                "sprint": 999999
            },
            format="json"
        )

        self.assertEqual(respuesta.status_code, 400)