from datetime import date
from decimal import Decimal
from unittest.mock import patch

from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.test import APITestCase

from .models import Producto
from .views import ProductoViewSet


class ProductoAPITests(APITestCase):
    """Pruebas del CRUD, JWT y del cambio a IsAuthenticated."""

    def setUp(self):
        self.producto = Producto.objects.create(
            nombre="Producto de prueba",
            descripcion="Descripción de prueba",
            categoria="General",
            precio=Decimal("1000.00"),
            stock=5,
            disponible=True,
            fecha_ingreso=date(2026, 1, 1),
        )
        self.lista_url = "/api/productos/"
        self.detalle_url = f"/api/productos/{self.producto.id}/"
        self.datos_validos = {
            "nombre": "Producto nuevo",
            "descripcion": "Creado en test",
            "categoria": "Test",
            "precio": "2500.00",
            "stock": 3,
            "disponible": True,
            "fecha_ingreso": "2026-02-01",
        }

    def test_listar_productos(self):
        respuesta = self.client.get(self.lista_url)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertIn("results", respuesta.data)
        self.assertEqual(len(respuesta.data["results"]), 1)

    def test_obtener_detalle(self):
        respuesta = self.client.get(self.detalle_url)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.data["nombre"], "Producto de prueba")

    def test_crear_producto(self):
        respuesta = self.client.post(self.lista_url, self.datos_validos, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Producto.objects.count(), 2)

    def test_actualizar_put(self):
        datos = dict(self.datos_validos, nombre="Producto actualizado PUT")
        respuesta = self.client.put(self.detalle_url, datos, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.nombre, "Producto actualizado PUT")

    def test_actualizar_patch(self):
        respuesta = self.client.patch(
            self.detalle_url, {"stock": 99}, format="json"
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock, 99)

    def test_eliminar_producto(self):
        respuesta = self.client.delete(self.detalle_url)
        self.assertEqual(respuesta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Producto.objects.filter(pk=self.producto.id).exists())

    def test_precio_negativo_devuelve_400(self):
        datos = dict(self.datos_validos, precio="-10.00")
        respuesta = self.client.post(self.lista_url, datos, format="json")
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login_jwt(self):
        User.objects.create_user(username="tester", password="Clave12345!")
        respuesta = self.client.post(
            "/api/token/",
            {"username": "tester", "password": "Clave12345!"},
            format="json",
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertIn("access", respuesta.data)
        self.assertIn("refresh", respuesta.data)

    def test_401_al_activar_is_authenticated(self):
        with patch.object(ProductoViewSet, "permission_classes", [IsAuthenticated]):
            respuesta = self.client.get(self.lista_url)
        self.assertEqual(respuesta.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_con_jwt_accede_al_activar_is_authenticated(self):
        User.objects.create_user(username="tester", password="Clave12345!")
        token = self.client.post(
            "/api/token/",
            {"username": "tester", "password": "Clave12345!"},
            format="json",
        ).data["access"]

        with patch.object(ProductoViewSet, "permission_classes", [IsAuthenticated]):
            self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
            respuesta = self.client.get(self.lista_url)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
