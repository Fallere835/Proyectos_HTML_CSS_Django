"""Rutas principales del proyecto Django."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Panel administrativo incluido por Django: http://127.0.0.1:8000/admin/
    path("admin/", admin.site.urls),
    # Delegamos la ruta raíz y las rutas del catálogo a nuestra app 'catalogo'.
    path("", include("catalogo.urls")),
]
