"""Configuración del proyecto Django — Biblioteca de Aula (uso educativo local)."""
from pathlib import Path

# Ruta base del proyecto (carpeta que contiene manage.py).
BASE_DIR = Path(__file__).resolve().parent.parent

# Clave secreta SOLO para práctica local en clase. Nunca publicar en producción.
SECRET_KEY = "django-insecure-clave-solo-para-clase-ulagos-no-usar-en-produccion"

# Modo depuración activado para ver mensajes de error detallados durante el aprendizaje.
DEBUG = True

# Direcciones locales permitidas para abrir el sitio en desarrollo.
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

# Aplicaciones instaladas: las que trae Django + nuestra aplicación 'catalogo'.
INSTALLED_APPS = [
    "django.contrib.admin",         # Panel administrativo automático (/admin/)
    "django.contrib.auth",          # Sistema de usuarios y contraseñas
    "django.contrib.contenttypes",  # Registro interno de modelos
    "django.contrib.sessions",      # Manejo de sesiones de usuario
    "django.contrib.messages",      # Mensajes temporales (ej. "Libro guardado")
    "django.contrib.staticfiles",   # Gestión de archivos CSS e imágenes estáticas
    "catalogo",                     # Nuestra aplicación de Biblioteca de Aula
]

# Capas intermedias que revisan cada solicitud y respuesta HTTP.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Archivo principal de rutas del proyecto.
ROOT_URLCONF = "biblioteca_config.urls"

# Configuración del motor de plantillas HTML de Django.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,  # Busca automáticamente la carpeta templates/ dentro de cada app
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "biblioteca_config.wsgi.application"

# Base de datos SQLite local (se crea automáticamente como archivo db.sqlite3).
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Idioma y zona horaria de Chile.
LANGUAGE_CODE = "es-cl"
TIME_ZONE = "America/Santiago"
USE_I18N = True
USE_TZ = True

# Prefijo de URL para los archivos estáticos (como estilos.css).
STATIC_URL = "static/"

# Tipo de identificador automático por defecto para los modelos.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
