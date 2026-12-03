# Proyecto 03 — Biblioteca de Aula con Django y SQLite

Aplicación web dinámica desarrollada en **Python + Django + SQLite + HTML + CSS**, **sin JavaScript**.
Continúa exactamente el mismo ejemplo visual y temático de `01_solo_html` y `02_html_css`, agregando persistencia real en base de datos, validación en el servidor, filtros por área y panel administrativo.

## Requisitos en Windows

- Python 3.10 o superior (`py --version`).
- VS Code (u otro editor) y un navegador web.
- Conexión a Internet la primera vez para instalar Django.

## Puesta en marcha paso a paso (PowerShell)

1. Abre en VS Code la carpeta `03_app_django` (donde está `manage.py`).
2. Abre una terminal nueva (`Terminal > Nueva terminal`) y ejecuta los comandos uno por uno:

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

3. Abre en tu navegador: `http://127.0.0.1:8000/`
4. Para detener el servidor, vuelve a la terminal y presiona `Ctrl + C`.

## Panel administrativo (opcional)

Para entrar a `http://127.0.0.1:8000/admin/`, crea un usuario administrador de prueba:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

## Verificar con pruebas automáticas

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test catalogo
```
