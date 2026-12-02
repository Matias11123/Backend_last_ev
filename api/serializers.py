from rest_framework import serializers

from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    """Serializador de Producto con validaciones y mensajes en español."""

    class Meta:
        model = Producto
        fields = [
            "id",
            "nombre",
            "descripcion",
            "categoria",
            "precio",
            "stock",
            "disponible",
            "fecha_ingreso",
        ]
        extra_kwargs = {
            "nombre": {
                "error_messages": {
                    "blank": "El nombre del producto es obligatorio.",
                    "required": "Debes indicar el nombre del producto.",
                }
            },
            "precio": {
                "error_messages": {
                    "required": "El precio es obligatorio.",
                    "invalid": "El precio debe ser un número válido.",
                }
            },
            "fecha_ingreso": {
                "error_messages": {
                    "required": "La fecha de ingreso es obligatoria.",
                    "invalid": "La fecha de ingreso debe tener el formato AAAA-MM-DD.",
                }
            },
        }

    def validate_nombre(self, value):
        value = value.strip()
        if len(value) < 3:
            raise serializers.ValidationError(
                "El nombre debe tener al menos 3 caracteres."
            )
        return value

    def validate_precio(self, value):
        if value < 0:
            raise serializers.ValidationError("El precio no puede ser negativo.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo.")
        return value
