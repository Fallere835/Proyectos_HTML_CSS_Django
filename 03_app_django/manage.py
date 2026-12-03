#!/usr/bin/env python
"""Utilidad de línea de comandos de Django para tareas administrativas."""
import os
import sys


def main():
    """Ejecuta las tareas administrativas del proyecto."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "biblioteca_config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "No se pudo importar Django. Verifica que está instalado y que "
            "estás usando el Python de tu entorno virtual (.venv)."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
