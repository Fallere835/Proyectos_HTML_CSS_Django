"""Pruebas automáticas para verificar el funcionamiento de la Biblioteca de Aula."""
from django.test import Client, TestCase
from django.urls import reverse

from .models import Libro


class CatalogoTests(TestCase):
    def test_pagina_inicial_sin_libros(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Todavía no hay libros para mostrar")

    def test_registrar_libro_valido_guarda_y_redirige(self):
        respuesta = self.client.post(
            reverse("inicio"),
            {
                "titulo": "El diablo de los números",
                "autor": "Hans Magnus Enzensberger",
                "area": "MAT",
                "anio": 1997,
            },
        )
        self.assertRedirects(respuesta, reverse("inicio"))
        self.assertEqual(Libro.objects.count(), 1)
        pagina = self.client.get(reverse("inicio"))
        self.assertContains(pagina, "El diablo de los números")
        self.assertContains(pagina, "Matemática")

    def test_validacion_servidor_rechaza_anio_invalido(self):
        respuesta = self.client.post(
            reverse("inicio"),
            {
                "titulo": "Libro imposible",
                "autor": "Autor de prueba",
                "area": "COM",
                "anio": 1500,
            },
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(Libro.objects.count(), 0)
        self.assertIn("anio", respuesta.context["formulario"].errors)

    def test_validacion_rechaza_campos_vacios(self):
        respuesta = self.client.post(
            reverse("inicio"),
            {"titulo": "   ", "autor": "", "area": "DID", "anio": 2024},
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(Libro.objects.count(), 0)
        self.assertTrue(respuesta.context["formulario"].errors)

    def test_filtro_por_area_mediante_get(self):
        Libro.objects.create(
            titulo="Álgebra básica", autor="Ana Solís", area="MAT", anio=2020
        )
        Libro.objects.create(
            titulo="Python práctico", autor="Luis Vera", area="COM", anio=2023
        )
        respuesta = self.client.get(reverse("inicio") + "?area=COM")
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Python práctico")
        self.assertNotContains(respuesta, "Álgebra básica")

    def test_eliminar_libro_solo_permite_post(self):
        libro = Libro.objects.create(
            titulo="Libro temporal", autor="Clara Soto", area="CIE", anio=2021
        )
        # GET debe ser rechazado con código 405 (Method Not Allowed)
        respuesta_get = self.client.get(reverse("eliminar_libro", args=[libro.id]))
        self.assertEqual(respuesta_get.status_code, 405)
        self.assertEqual(Libro.objects.count(), 1)

        # POST debe eliminar el registro y redirigir
        respuesta_post = self.client.post(reverse("eliminar_libro", args=[libro.id]))
        self.assertRedirects(respuesta_post, reverse("inicio"))
        self.assertEqual(Libro.objects.count(), 0)

    def test_proteccion_csrf_rechaza_post_sin_token(self):
        cliente_estricto = Client(enforce_csrf_checks=True)
        respuesta = cliente_estricto.post(
            reverse("inicio"),
            {
                "titulo": "Intento sin token",
                "autor": "Alguien",
                "area": "MAT",
                "anio": 2024,
            },
        )
        self.assertEqual(respuesta.status_code, 403)
        self.assertEqual(Libro.objects.count(), 0)
