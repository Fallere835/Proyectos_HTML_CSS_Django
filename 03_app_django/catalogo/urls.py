"""Rutas específicas de la aplicación 'catalogo'."""
from django.urls import path
from . import views

urlpatterns = [
    # Página principal: http://127.0.0.1:8000/
    path("", views.inicio, name="inicio"),
    # Acción para eliminar un libro por su identificador numérico
    path("eliminar/<int:libro_id>/", views.eliminar_libro, name="eliminar_libro"),
]
