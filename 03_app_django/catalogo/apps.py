from django.apps import AppConfig


class CatalogoConfig(AppConfig):
    """Metadatos de configuración de la aplicación 'catalogo'."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "catalogo"
    verbose_name = "Catálogo de la Biblioteca"
