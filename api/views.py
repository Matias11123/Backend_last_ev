from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Producto
from .serializers import ProductoSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    """CRUD completo de productos.

    Endpoints generados por el router:

        GET    /api/productos/          -> listar
        POST   /api/productos/          -> crear
        GET    /api/productos/<id>/     -> detalle
        PUT    /api/productos/<id>/     -> actualizar (completo)
        PATCH  /api/productos/<id>/     -> actualizar (parcial)
        DELETE /api/productos/<id>/     -> eliminar

    NOTA PARA LA REVISIÓN: la API queda abierta (AllowAny).
    Para exigir JWT, comenta la línea de AllowAny y descomenta la de
    IsAuthenticated que está justo debajo.
    """

    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [AllowAny]
    # permission_classes = [IsAuthenticated]
