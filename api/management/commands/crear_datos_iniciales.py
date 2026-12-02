from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import Group, Permission, User
from django.core.management.base import BaseCommand

from api.models import Producto


class Command(BaseCommand):
    """Crea de forma idempotente los datos de demostración.

    - Superusuario: admin / Admin12345!
    - Grupo "Operadores" con permisos view + add (sin change ni delete).
    - Usuario operador1 / Operador12345! (is_staff, NO superusuario).
    - 8 productos de ejemplo.

    Se puede ejecutar varias veces sin duplicar registros.
    """

    help = "Carga superusuario, grupo Operadores, operador y productos de ejemplo."

    def handle(self, *args, **options):
        self.crear_superusuario()
        self.crear_grupo_operadores()
        self.crear_operador()
        self.crear_productos()
        self.stdout.write(self.style.SUCCESS("Datos iniciales creados correctamente."))

    def crear_superusuario(self):
        admin, _ = User.objects.get_or_create(
            username="admin",
            defaults={
                "email": "admin@inventario.local",
                "first_name": "Administrador",
                "last_name": "General",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        # Se asegura la contraseña de demo en cada ejecución.
        admin.is_staff = True
        admin.is_superuser = True
        admin.set_password("Admin12345!")
        admin.save()
        self.stdout.write("  Superusuario 'admin' listo.")

    def crear_grupo_operadores(self):
        grupo, _ = Group.objects.get_or_create(name="Operadores")
        permisos = Permission.objects.filter(
            content_type__app_label="api",
            codename__in=["view_producto", "add_producto"],
        )
        # Solo view + add: se quitan change y delete si existieran.
        grupo.permissions.set(permisos)
        self.stdout.write("  Grupo 'Operadores' configurado (view + add).")

    def crear_operador(self):
        operador, _ = User.objects.get_or_create(
            username="operador1",
            defaults={
                "email": "operador1@inventario.local",
                "first_name": "Operador",
                "last_name": "Uno",
                "is_staff": True,
                "is_superuser": False,
            },
        )
        operador.is_staff = True
        operador.is_superuser = False
        operador.set_password("Operador12345!")
        operador.save()

        grupo = Group.objects.get(name="Operadores")
        operador.groups.set([grupo])
        self.stdout.write("  Usuario 'operador1' listo y asignado al grupo.")

    def crear_productos(self):
        hoy = date.today()
        productos = [
            {
                "nombre": "Teclado mecánico RGB",
                "descripcion": "Teclado mecánico con switches azules y retroiluminación.",
                "categoria": "Periféricos",
                "precio": Decimal("45990.00"),
                "stock": 25,
                "disponible": True,
                "fecha_ingreso": hoy - timedelta(days=10),
            },
            {
                "nombre": "Mouse inalámbrico ergonómico",
                "descripcion": "Mouse con conexión 2.4 GHz y batería recargable.",
                "categoria": "Periféricos",
                "precio": Decimal("18990.00"),
                "stock": 40,
                "disponible": True,
                "fecha_ingreso": hoy - timedelta(days=8),
            },
            {
                "nombre": "Monitor LED 24 pulgadas",
                "descripcion": "Monitor Full HD 75 Hz con entrada HDMI.",
                "categoria": "Pantallas",
                "precio": Decimal("129990.00"),
                "stock": 12,
                "disponible": True,
                "fecha_ingreso": hoy - timedelta(days=15),
            },
            {
                "nombre": "Notebook 14 pulgadas",
                "descripcion": "Notebook con 16 GB RAM y SSD de 512 GB.",
                "categoria": "Computación",
                "precio": Decimal("799990.00"),
                "stock": 6,
                "disponible": True,
                "fecha_ingreso": hoy - timedelta(days=5),
            },
            {
                "nombre": "Audífonos Bluetooth",
                "descripcion": "Audífonos over-ear con cancelación de ruido.",
                "categoria": "Audio",
                "precio": Decimal("59990.00"),
                "stock": 18,
                "disponible": True,
                "fecha_ingreso": hoy - timedelta(days=3),
            },
            {
                "nombre": "Webcam Full HD",
                "descripcion": "Cámara web 1080p con micrófono integrado.",
                "categoria": "Periféricos",
                "precio": Decimal("34990.00"),
                "stock": 0,
                "disponible": False,
                "fecha_ingreso": hoy - timedelta(days=20),
            },
            {
                "nombre": "Disco SSD 1 TB",
                "descripcion": "Unidad de estado sólido SATA III de 1 TB.",
                "categoria": "Almacenamiento",
                "precio": Decimal("89990.00"),
                "stock": 30,
                "disponible": True,
                "fecha_ingreso": hoy - timedelta(days=12),
            },
            {
                "nombre": "Silla ergonómica de oficina",
                "descripcion": "Silla con soporte lumbar y apoyabrazos ajustables.",
                "categoria": "Mobiliario",
                "precio": Decimal("149990.00"),
                "stock": 9,
                "disponible": True,
                "fecha_ingreso": hoy - timedelta(days=2),
            },
        ]

        creados = 0
        for datos in productos:
            _, fue_creado = Producto.objects.get_or_create(
                nombre=datos["nombre"], defaults=datos
            )
            if fue_creado:
                creados += 1

        self.stdout.write(
            f"  Productos de ejemplo: {creados} nuevos (total {Producto.objects.count()})."
        )
