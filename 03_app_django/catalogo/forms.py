"""Formularios de Django vinculados al modelo Libro."""
from django import forms
from .models import Libro


class LibroForm(forms.ModelForm):
    """Construye y valida el formulario de registro a partir de la clase Libro."""

    class Meta:
        model = Libro
        fields = ["titulo", "autor", "area", "anio"]
        labels = {
            "titulo": "Título del libro",
            "autor": "Autor o autora",
            "area": "Área temática",
            "anio": "Año de publicación",
        }
        widgets = {
            "titulo": forms.TextInput(attrs={"placeholder": "Ej: Álgebra lineal aplicada"}),
            "autor": forms.TextInput(attrs={"placeholder": "Ej: Gabriela Soto"}),
            "area": forms.Select(),
            "anio": forms.NumberInput(attrs={"min": 1900, "max": 2030}),
        }

    def clean_anio(self):
        """Validación en el servidor: comprueba que el año esté en un rango razonable."""
        anio = self.cleaned_data["anio"]
        if anio < 1900 or anio > 2030:
            raise forms.ValidationError(
                "Ingresa un año de publicación entre 1900 y 2030."
            )
        return anio
