"""Vistas de la Biblioteca de Aula (lógica del servidor en Python)."""
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import LibroForm
from .models import Libro


def inicio(request):
    """Muestra el catálogo, filtra por área (GET) y registra libros nuevos (POST)."""
    # 1. Si llega un envío de formulario (método POST), validamos y guardamos.
    if request.method == "POST":
        formulario = LibroForm(request.POST)
        if formulario.is_valid():
            libro_nuevo = formulario.save()
            messages.success(
                request,
                f"Libro «{libro_nuevo.titulo}» guardado correctamente en SQLite.",
            )
            return redirect("inicio")
    else:
        formulario = LibroForm()

    # 2. Revisamos si el usuario hizo clic en algún filtro de área (?area=MAT).
    area_seleccionada = request.GET.get("area", "").strip()
    codigos_validos = [codigo for codigo, _ in Libro.AREAS]

    if area_seleccionada in codigos_validos:
        libros = Libro.objects.filter(area=area_seleccionada)
    else:
        area_seleccionada = ""
        libros = Libro.objects.all()

    # 3. Calculamos un resumen dinámico con Python (sin datos escritos a mano).
    total_general = Libro.objects.count()
    resumen_areas = []
    for codigo, nombre in Libro.AREAS:
        cantidad = Libro.objects.filter(area=codigo).count()
        resumen_areas.append(
            {"codigo": codigo, "nombre": nombre, "cantidad": cantidad}
        )

    # 4. Enviamos los datos a la plantilla HTML en un diccionario llamado 'contexto'.
    contexto = {
        "formulario": formulario,
        "libros": libros,
        "total_general": total_general,
        "resumen_areas": resumen_areas,
        "area_seleccionada": area_seleccionada,
    }
    return render(request, "catalogo/inicio.html", contexto)


@require_POST
def eliminar_libro(request, libro_id):
    """Elimina un libro existente mediante una petición POST segura."""
    libro = get_object_or_404(Libro, id=libro_id)
    titulo = libro.titulo
    libro.delete()
    messages.info(request, f"Libro «{titulo}» eliminado del catálogo.")
    return redirect("inicio")
