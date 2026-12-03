"""Registro del modelo Libro en el panel administrativo de Django (/admin/)."""
from django.contrib import admin
from .models import Libro


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    """Personaliza cómo se visualizan y buscan los libros en el panel admin."""

    list_display = ("titulo", "autor", "area", "anio", "creado_en")
    list_filter = ("area", "anio")
    search_fields = ("titulo", "autor")
