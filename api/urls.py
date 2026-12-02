from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ProductoViewSet

# Router que genera automáticamente las rutas CRUD del ViewSet.
router = DefaultRouter()
router.register(r"productos", ProductoViewSet, basename="producto")

urlpatterns = [
    # Rutas CRUD de la API
    path("", include(router.urls)),
]
