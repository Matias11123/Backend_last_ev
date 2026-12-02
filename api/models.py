from django.core.validators import MinValueValidator
from django.db import models


class Producto(models.Model):
    """Entidad principal del sistema: un producto del inventario."""

    nombre = models.CharField(
        "nombre",
        max_length=120,
        help_text="Nombre comercial del producto.",
    )
    descripcion = models.TextField(
        "descripción",
        blank=True,
        help_text="Descripción detallada del producto.",
    )
    categoria = models.CharField(
        "categoría",
        max_length=60,
        default="General",
    )
    precio = models.DecimalField(
        "precio",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Precio unitario en pesos, no puede ser negativo.",
    )
    stock = models.IntegerField(
        "stock",
        default=0,
        validators=[MinValueValidator(0)],
        help_text="Unidades disponibles en bodega.",
    )
    disponible = models.BooleanField(
        "disponible",
        default=True,
        help_text="Indica si el producto está a la venta.",
    )
    fecha_ingreso = models.DateField(
        "fecha de ingreso",
        help_text="Fecha en que el producto ingresó al inventario.",
    )

    class Meta:
        verbose_name = "producto"
        verbose_name_plural = "productos"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.categoria}) - ${self.precio}"
