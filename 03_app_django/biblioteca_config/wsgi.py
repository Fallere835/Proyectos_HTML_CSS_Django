"""Punto de entrada WSGI para servidores compatibles con Python."""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "biblioteca_config.settings")
application = get_wsgi_application()
