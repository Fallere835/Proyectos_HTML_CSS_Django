"""Modelos de datos de la Biblioteca de Aula."""
from django.db import models


class Libro(models.Model):
    """Representa un libro guardado como fila en la tabla catalogo_libro de SQLite."""

    # Opciones permitidas para el campo 'area': (valor_en_base_de_datos, texto_visible)
    AREAS = [
        ("MAT", "Matemática"),
        ("COM", "Computación"),
        ("DID", "Didáctica"),
        ("CIE", "Ciencias"),
    ]

    titulo = models.CharField("Título del libro", max_length=120)
    autor = models.CharField("Autor o autora", max_length=100)
    area = models.CharField("Área temática", max_length=3, choices=AREAS, default="MAT")
    anio = models.IntegerField("Año de publicación", default=2024)
    creado_en = models.DateTimeField("Fecha de registro", auto_now_add=True)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "Libro"
        verbose_name_plural = "Libros"

    def __str__(self):
        return f"{self.titulo} ({self.anio})"
