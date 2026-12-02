# Inventario de Productos - API RESTful con Django

Evaluación de **Programación Back End (INACAP)**. API RESTful construida con
Django + Django REST Framework, panel de administración personalizado en
español, gestión de usuarios y grupos, autenticación **JWT** con SimpleJWT y un
front end simple en HTML/CSS/JavaScript que consume la API.

Entidad principal: **Producto** (nombre, descripción, categoría, precio, stock,
disponible y fecha de ingreso).

---

## Requisitos

- Python 3.10 o superior (probado con Python 3.14 y Django 6.1)
- pip

## Instalación paso a paso

```bash
# 1. Crear y activar el entorno virtual
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# Windows (CMD)
venv\Scripts\activate.bat
# Linux / macOS
source venv/bin/activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Aplicar migraciones
python manage.py migrate

# 4. Crear superusuario, grupo, operador y datos de ejemplo
python manage.py crear_datos_iniciales
```

El comando `crear_datos_iniciales` es **idempotente**: puedes ejecutarlo varias
veces sin duplicar usuarios, grupos ni productos.

## Credenciales de demostración

| Rol | Usuario | Contraseña | Acceso |
| --- | --- | --- | --- |
| Superusuario | `admin` | `Admin12345!` | Admin completo + API |
| Operador (grupo "Operadores") | `operador1` | `Operador12345!` | Admin limitado: solo ver y agregar productos |

Panel de administración: <http://127.0.0.1:8000/admin/>

El grupo **Operadores** tiene únicamente los permisos `view_producto` y
`add_producto` (sin `change` ni `delete`), lo que permite demostrar la
restricción en el admin y en la API.

## Levantar el servidor

```bash
python manage.py runserver
```

- API: <http://127.0.0.1:8000/api/>
- Admin: <http://127.0.0.1:8000/admin/>
- Navegador DRF (Browsable API): abre cualquier endpoint en el navegador.

## Endpoints de la API

| Método | Endpoint | Descripción |
| --- | --- | --- |
| GET | `/api/productos/` | Listar productos (paginado) |
| POST | `/api/productos/` | Crear producto |
| GET | `/api/productos/<id>/` | Ver detalle |
| PUT | `/api/productos/<id>/` | Actualizar completo |
| PATCH | `/api/productos/<id>/` | Actualizar parcial |
| DELETE | `/api/productos/<id>/` | Eliminar |
| POST | `/api/token/` | Obtener token JWT (access + refresh) |
| POST | `/api/token/refresh/` | Renovar access token |
| POST | `/api/token/verify/` | Verificar token |

### Ejemplos con curl

```bash
# Listar (GET)
curl http://127.0.0.1:8000/api/productos/

# Crear (POST)
curl -X POST http://127.0.0.1:8000/api/productos/ \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Producto de prueba","descripcion":"Demo","categoria":"Test","precio":"1990.00","stock":10,"disponible":true,"fecha_ingreso":"2026-01-15"}'

# Detalle (GET)
curl http://127.0.0.1:8000/api/productos/1/

# Actualizar completo (PUT)
curl -X PUT http://127.0.0.1:8000/api/productos/1/ \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Producto actualizado","descripcion":"Demo","categoria":"Test","precio":"2990.00","stock":5,"disponible":true,"fecha_ingreso":"2026-01-15"}'

# Actualizar parcial (PATCH)
curl -X PATCH http://127.0.0.1:8000/api/productos/1/ \
  -H "Content-Type: application/json" \
  -d '{"stock":99}'

# Eliminar (DELETE)
curl -X DELETE http://127.0.0.1:8000/api/productos/1/

# Login JWT
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"Admin12345!"}'

# Usar el token en una petición protegida
curl http://127.0.0.1:8000/api/productos/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

En PowerShell puedes usar `curl.exe` en lugar de `curl` para evitar el alias de
`Invoke-WebRequest`.

## Activar JWT / IsAuthenticated durante la revisión

La API queda **abierta (AllowAny)** por defecto, tal como pide la evaluación.
Para exigir token JWT:

1. Abre `api/views.py`.
2. En la clase `ProductoViewSet`, comenta esta línea:

   ```python
   permission_classes = [AllowAny]
   ```

3. Descomenta esta línea (ya está escrita debajo):

   ```python
   # permission_classes = [IsAuthenticated]
   ```

4. Guarda y listo. Sin token, la API responderá **401 Unauthorized**. Con el
   header `Authorization: Bearer <token>` responderá normalmente.

El import `from rest_framework.permissions import IsAuthenticated` ya está
incluido, no necesitas agregarlo.

## Front end

Abre el archivo `frontend/index.html` directamente en el navegador o sírvelo con
un servidor local:

```bash
# Opción 1: abrir directamente
start frontend/index.html        # Windows
# xdg-open frontend/index.html   # Linux

# Opción 2: servidor local (recomendado)
python -m http.server 5500 --directory frontend
# Luego abre http://127.0.0.1:5500
```

El front end incluye:

- Tabla que consume `GET /api/productos/`.
- Formulario que crea con `POST`.
- Botones para editar (`PUT`) y eliminar (`DELETE`) por fila.
- Login JWT (`POST /api/token/`) que guarda el token en `localStorage` y lo
  envía como `Authorization: Bearer <token>`.
- Mensajes de éxito/error visibles (incluido "401 – debes iniciar sesión").

`django-cors-headers` está configurado con `CORS_ALLOW_ALL_ORIGINS = True`
**solo para desarrollo**, de modo que el front puede consumir la API desde otro
origen o abriendo el HTML con `file://`.

## Pruebas

```bash
python manage.py test api -v 2
```

Las pruebas cubren: listar, detalle, crear, PUT, PATCH, DELETE, validación de
precio negativo (400), login JWT, y el comportamiento 401 al activar
`IsAuthenticated` (más el acceso correcto con token).

## Estructura del proyecto

```
BackendAPI/
├── config/                 # Configuración del proyecto (settings, urls)
├── api/                    # App principal
│   ├── models.py           # Modelo Producto
│   ├── serializers.py      # ProductoSerializer con validaciones
│   ├── views.py            # ProductoViewSet (CRUD)
│   ├── urls.py             # Rutas de la API + JWT
│   ├── permissions.py      # PermisosPorGrupo (DjangoModelPermissions)
│   ├── admin.py            # Admin personalizado
│   ├── tests.py            # Pruebas del CRUD y JWT
│   └── management/commands/crear_datos_iniciales.py
├── frontend/index.html     # Front end (HTML + CSS + JS)
├── requirements.txt
└── manage.py
```

## Cómo se cubre la rúbrica (100 pts)

1. **Admin personalizado + superusuario (10):** `api/admin.py` con
   `list_display`, `list_filter`, `search_fields`, `ordering`, `list_per_page`
   y cabecera de bienvenida. Superusuario `admin` creado por el comando.
2. **Usuario sin privilegios en grupo (10):** `operador1` con `is_staff=True`,
   `is_superuser=False` y grupo "Operadores" (solo view + add).
3. **Admin en español (10):** `LANGUAGE_CODE='es-es'`, `LocaleMiddleware`,
   `verbose_name`/`verbose_name_plural` y `TIME_ZONE='America/Santiago'`.
4. **CRUD completo (40):** `ProductoViewSet` + `DefaultRouter` con GET, POST,
   PUT, PATCH y DELETE; códigos 200/201/204/400/404; paginación; JSON +
   BrowsableAPI.
5. **Front End (15):** `frontend/index.html` consume GET, POST, PUT y DELETE.
6. **JWT (15):** `JWTAuthentication`, `/api/token/`, `/api/token/refresh/`,
   `/api/token/verify/` y activación de `IsAuthenticated` en 5 segundos.
