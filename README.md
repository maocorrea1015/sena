# RFactus

Proyecto de grado de Yulieth Mona Morales para la tecnología en Análisis y Desarrollo de Software.

Este proyecto Django permite consumir una API externa de facturación, validar información de facturas electrónicas y administrar productos. Incluye autenticación obligatoria, registro de productos, facturación y consulta de facturas.

## Características

- ✅ Inicio de sesión obligatorio para usar el sistema
- ✅ Registro y listado de productos
- ✅ Generación y validación de facturas electrónicas
- ✅ Consulta de facturas mediante API externa
- ✅ Interfaz con tema morado y estilo moderno

## Requisitos

- Python 3.8 o superior
- Virtual environment (`venv`)
- Dependencias del archivo `requirements.txt`

## Instalación paso a paso

1. Clona el repositorio:

```bash
git clone https://github.com/lars505/RFactus.git
cd RFactus
```

2. Crea el entorno virtual y actívalo:

```bash
python -m venv venv
source venv/bin/activate
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

4. Crea el archivo `.env` en la raíz del proyecto y agrega las variables necesarias para la API:

```bash
url_api=
username=
password=
client_id=
client_secret=
```

5. Asegúrate de que `core/settings.py` configure estas variables con `python-decouple`:

```python
API_URL = config('url_api')
API_USERNAME = config('username')
API_PASSWORD = config('password')
API_CLIENT_ID = config('client_id')
API_CLIENT_SECRET = config('client_secret')
```

6. Ejecuta las migraciones para crear la base de datos y el usuario administrador:

```bash
python manage.py migrate
```

7. Inicia el servidor de desarrollo:

```bash
python manage.py runserver
```

8. Accede a la aplicación en tu navegador:

```text
http://127.0.0.1:8000/
```

## Credenciales de acceso

- Usuario: `admin`
- Contraseña: `admin`

> El sistema crea automáticamente el usuario administrador `admin` si no existe.

## Uso básico

1. Abre el navegador y entra a la URL del proyecto.
2. Inicia sesión con las credenciales de administrador.
3. Registra productos desde la sección "Registrar Productos".
4. Genera facturas desde la sección "Facturación".
5. Revisa facturas ya creadas en la sección "Facturas".

## Notas

- Este proyecto está pensado como un prototipo de grado para la gestión de facturación electrónica.
- Si deseas cambiar las credenciales o las variables de la API, edita el archivo `.env` y reinicia el servidor.

## Contribución

1. Haz fork del proyecto.
2. Crea una rama nueva (`git checkout -b feature/nombre`).
3. Realiza tus cambios.
4. Haz commit de tus cambios.
5. Haz push a tu rama.
6. Abre un Pull Request.














