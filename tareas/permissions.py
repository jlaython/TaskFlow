from rest_framework.permissions import (
    BasePermission,
    DjangoModelPermissions
)


class AuthenticatedDjangoModelPermissions(DjangoModelPermissions):
    """
    Exige autenticación y permisos de Django
    para realizar operaciones sobre los modelos.
    """

    perms_map = {
        "GET": ["%(app_label)s.view_%(model_name)s"],
        "OPTIONS": [],
        "HEAD": [],
        "POST": ["%(app_label)s.add_%(model_name)s"],
        "PUT": ["%(app_label)s.change_%(model_name)s"],
        "PATCH": ["%(app_label)s.change_%(model_name)s"],
        "DELETE": ["%(app_label)s.delete_%(model_name)s"],
    }

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        return super().has_permission(request, view)