from django.contrib import admin

from .models import Producto

# Personalización de la cabecera y bienvenida del panel de administración.
admin.site.site_header = "Administración - Inventario de Productos"
admin.site.site_title = "Inventario API"
admin.site.index_title = "Bienvenido al panel de gestión de productos"


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """Configuración personalizada del modelo Producto en el admin."""

    list_display = (
        "nombre",
        "categoria",
        "precio",
        "stock",
        "disponible",
        "fecha_ingreso",
    )
    list_filter = ("categoria", "disponible", "fecha_ingreso")
    search_fields = ("nombre", "descripcion", "categoria")
    ordering = ("nombre",)
    list_per_page = 10
    list_editable = ("disponible",)
    date_hierarchy = "fecha_ingreso"
