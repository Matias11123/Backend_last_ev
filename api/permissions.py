from rest_framework.permissions import DjangoModelPermissions


class PermisosPorGrupo(DjangoModelPermissions):
    """Permiso DRF basado en los permisos del modelo/grupo del usuario.

    Mapea los verbos HTTP a los permisos de Django:
      - GET/HEAD/OPTIONS  -> view_<modelo>
      - POST              -> add_<modelo>
      - PUT/PATCH         -> change_<modelo>
      - DELETE            -> delete_<modelo>

    Está pensado para demostrar la restricción del grupo "Operadores"
    (solo view + add). NO se aplica todavía en las vistas porque la API
    debe quedar abierta para la revisión en clases.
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
