# De HTML puro a una aplicación web con Django

**Guía de clase y material de estudio**  
**Tres proyectos progresivos unidos por un mismo ejemplo: _Biblioteca de Aula_**

- **Institución:** Universidad de Los Lagos — Pedagogía en Matemática y Computación
- **Asignatura:** Diseño y Programación Web
- **Docente:** Felipe Antonio Olivares Acuña
- **Entorno:** Windows, VS Code, Python, Django y SQLite (**sin JavaScript**)
- **Versión imprimible:** también disponible en [LaTeX](guia/fuentes/guia_clase_html_css_django.tex) y [PDF](guia/pdf/guia_clase_html_css_django.pdf).

> [!NOTE]
> **¿Qué aprenderán con este repositorio?**  
> Esta guía acompaña tres proyectos reales que trabajan exactamente el mismo caso: una **Biblioteca de Aula** con libros de Matemática, Computación, Didáctica y Ciencias. Verás cómo evoluciona un mismo sitio desde un archivo **HTML** simple (`01_solo_html`), pasando por su diseño con **CSS** (`02_html_css`), hasta convertirse en una aplicación dinámica con **Django y SQLite** (`03_app_django`) que guarda, valida, filtra y elimina registros reales.

---

## Tabla de contenidos

1. [Cómo descargar este repositorio y leer esta guía en VS Code](#0-cómo-descargar-este-repositorio-y-leer-esta-guía-en-vs-code)
2. [Panorama general: una misma idea en tres etapas](#1-panorama-general-una-misma-idea-en-tres-etapas)
3. [Proyecto 01: Página estática con solo HTML (`01_solo_html`)](#2-proyecto-01-página-estática-con-solo-html-01_solo_html)
4. [Proyecto 02: Mismo contenido, nueva presentación con CSS (`02_html_css`)](#3-proyecto-02-mismo-contenido-nueva-presentación-con-css-02_html_css)
5. [Proyecto 03: Aplicación web dinámica con Django y SQLite (`03_app_django`)](#4-proyecto-03-aplicación-web-dinámica-con-django-y-sqlite-03_app_django)
   - [4.1. Arquitectura MVT y ciclo Petición–Respuesta](#41-qué-es-django-y-cómo-funciona-su-arquitectura-mvt)
   - [4.2. Mapa completo de archivos y conexiones](#42-mapa-completo-de-archivos-de-03_app_django)
   - [4.3. Puesta en marcha paso a paso en Windows (VS Code + PowerShell)](#43-puesta-en-marcha-paso-a-paso-en-windows-vs-code--powershell)
   - [4.4. Explicación detallada de cada archivo, clase y librería de Django](#44-explicación-detallada-y-sencilla-de-cada-archivo-clase-y-librería-de-django)
   - [4.5. Glosario rápido de clases, librerías y herramientas vistas en Django](#45-glosario-rápido-de-clases-librerías-y-herramientas-vistas-en-django)
6. [¿Por qué no usamos JavaScript? ¿Y qué papel cumplen librerías como Seaborn?](#5-por-qué-no-usamos-javascript-y-qué-papel-cumplen-librerías-como-seaborn)
7. [Guía práctica para la sesión de hoy y resolución de problemas](#6-guía-práctica-para-la-sesión-de-hoy-y-resolución-de-problemas)

---

## 0. Cómo descargar este repositorio y leer esta guía en VS Code

1. **Descarga el repositorio** en tu computador usando una de estas dos opciones:
   - **Con Git (recomendado):** abre PowerShell en la carpeta donde guardas tus proyectos y ejecuta:
     ```powershell
     git clone <URL_DEL_REPOSITORIO>
     ```
   - **Sin Git:** en la página de GitHub, haz clic en el botón verde **Code > Download ZIP** y descomprime la carpeta en un lugar conocido (por ejemplo, Escritorio o Documentos).
2. **Abre la carpeta en Visual Studio Code:** selecciona **Archivo > Abrir carpeta** y elige la carpeta descargada. Verás las subcarpetas `01_solo_html`, `02_html_css`, `03_app_django` y `guia` en el explorador lateral.
3. **Lee este `README.md` con vista previa formateada en VS Code:** abre el archivo `README.md` y presiona **`Ctrl + Shift + V`** (o haz clic en el ícono de *Abrir vista previa* arriba a la derecha).

> [!TIP]
> GitHub muestra automáticamente todos los diagramas de esta guía. Si quieres ver los diagramas también renderizados dentro de la vista previa de VS Code, puedes instalar la extensión gratuita **Markdown Preview Mermaid Support** (o consultar el archivo [guia/pdf/guia_clase_html_css_django.pdf](guia/pdf/guia_clase_html_css_django.pdf)).

4. Ten a mano un navegador web (Chrome, Edge o Firefox). Cada vez que edites un archivo, guarda con **`Ctrl + S`** y recarga la pestaña del navegador con **`F5`** (o **`Ctrl + F5`** si modificas CSS).

---

## 1. Panorama general: una misma idea en tres etapas

En clases anteriores trabajamos con **Python**, **Programación Orientada a Objetos (POO)** y bases de datos **SQLite**. Hoy daremos el salto completo hacia la web viendo con claridad qué hace cada tecnología y por qué se necesitan juntas.

```mermaid
flowchart LR
    P1["Proyecto 01: Solo HTML
    (01_solo_html)
    Estructura y contenido fijos.
    Sin estilos ni base de datos."]
    P2["Proyecto 02: HTML + CSS
    (02_html_css)
    Mismo contenido, ahora con
    diseño, colores y orden visual."]
    P3["Proyecto 03: Django + SQLite
    (03_app_django)
    Servidor Python que guarda,
    valida, filtra y actualiza datos."]

    P1 -->|"Agrega estilos.css y class"| P2
    P2 -->|"Agrega Python, Django y SQLite"| P3
```

| Carpeta | Tecnologías | Cómo se abre | Qué logra y qué le falta |
| :--- | :--- | :--- | :--- |
| `01_solo_html` | HTML5 puro | Doble clic en `index.html` | Muestra títulos, listas, tabla y formulario, pero sin diseño y sin guardar nada. |
| `02_html_css` | HTML5 + CSS3 | Doble clic en `index.html` | Se ve profesional y legible, pero los libros siguen escritos a mano en el archivo. |
| `03_app_django` | Python + Django + SQLite + HTML + CSS | Servidor local con `runserver` | Guarda libros reales en `db.sqlite3`, valida errores, filtra por área y permite borrar registros. |

> [!IMPORTANT]
> **Aclaración sobre librerías como Seaborn**
> - **¿Se usan librerías de Python como Seaborn para diseñar la página?** No. **CSS** se encarga del diseño visual de la interfaz web (colores, fuentes, tarjetas, botones, tablas). En cambio, **Seaborn** y **Matplotlib** son librerías de Python para crear *gráficos estadísticos* a partir de datos, no para diseñar páginas HTML. En la [Sección 5](#5-por-qué-no-usamos-javascript-y-qué-papel-cumplen-librerías-como-seaborn) explicamos esta diferencia en detalle y mostramos cómo podrían integrarse en el futuro sin usar JavaScript.
> - **Relación con su proyecto:** la Biblioteca de Aula es un ejemplo de práctica para entender las piezas de Django; no es la solución del sistema de horarios docentes, pero usa exactamente los mismos fundamentos (modelos, formularios, vistas, rutas, plantillas y panel `/admin/`).

---

## 2. Proyecto 01: Página estática con solo HTML (`01_solo_html`)

### ¿Qué hace este proyecto y cómo abrirlo?

**HTML** (*HyperText Markup Language*) no es un lenguaje de programación: es un **lenguaje de marcado**. Su trabajo es decirle al navegador *qué es cada cosa* (un título principal, un párrafo, una lista, una tabla, un formulario), sin preocuparse todavía de colores ni estética.

**Pasos para probarlo:**
1. Entra a la carpeta `01_solo_html` y abre `index.html` en VS Code para leer su código.
2. En el Explorador de Windows, haz doble clic en `01_solo_html\index.html` para abrirlo en tu navegador.
3. Observa cómo el navegador usa su estilo por defecto (fondo blanco, texto negro con fuente Times New Roman, enlaces azules subrayados).
4. Prueba llenar el formulario al final y presiona **Guardar libro**: verás que los datos solo aparecen en la barra de direcciones y **no se agregan a la tabla**.

### Estructura visual del documento HTML

```mermaid
flowchart TD
    HTML["html (lang=es)"] --> HEAD["head
    Metadatos no visibles
    (charset, viewport, title)"]
    HTML --> BODY["body
    Contenido visible"]
    BODY --> HEADER["header
    Título h1, subtítulo y nav"]
    BODY --> MAIN["main
    Contenido principal"]
    BODY --> FOOTER["footer
    Pie de página"]
    MAIN --> S1["section #acerca
    Descripción y lista ul"]
    MAIN --> S2["section #catalogo
    Tabla table fija (4 libros)"]
    MAIN --> S3["section #registrar
    Formulario form visual"]
```

### Código completo de `01_solo_html/index.html`

```html
<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Biblioteca de Aula — Solo HTML</title>
</head>
<body>
    <header>
        <p>Universidad de Los Lagos — Ejemplo 01 (Solo HTML)</p>
        <h1>Biblioteca de Aula</h1>
        <p>Catálogo de recursos educativos para Pedagogía en Matemática y Computación.</p>
        <nav aria-label="Navegación principal">
            <a href="#acerca">Acerca de</a> |
            <a href="#catalogo">Catálogo</a> |
            <a href="#registrar">Registrar libro</a>
        </nav>
    </header>

    <main>
        <section id="acerca">
            <h2>¿Qué es esta biblioteca?</h2>
            <p>
                Esta página muestra una versión básica de nuestra biblioteca de aula.
                Está construida únicamente con <strong>HTML</strong>, el lenguaje que define
                la estructura y el significado del contenido.
            </p>
            <p>Las áreas disponibles en el catálogo son:</p>
            <ul>
                <li>Matemática</li>
                <li>Computación</li>
                <li>Didáctica</li>
                <li>Ciencias</li>
            </ul>
        </section>

        <section id="catalogo">
            <h2>Catálogo de libros</h2>
            <p>Total de libros registrados en esta página fija: <strong>4</strong>.</p>

            <table border="1">
                <caption>Libros disponibles en la biblioteca (datos escritos a mano)</caption>
                <thead>
                    <tr>
                        <th scope="col">Título</th>
                        <th scope="col">Autor o autora</th>
                        <th scope="col">Área</th>
                        <th scope="col">Año</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>El diablo de los números</td>
                        <td>Hans Magnus Enzensberger</td>
                        <td>Matemática</td>
                        <td>1997</td>
                    </tr>
                    <tr>
                        <td>Aprende a pensar como un programador con Python</td>
                        <td>Allen Downey</td>
                        <td>Computación</td>
                        <td>2015</td>
                    </tr>
                    <tr>
                        <td>Didáctica de las matemáticas para maestros</td>
                        <td>Juan D. Godino</td>
                        <td>Didáctica</td>
                        <td>2004</td>
                    </tr>
                    <tr>
                        <td>Breve historia del tiempo</td>
                        <td>Stephen Hawking</td>
                        <td>Ciencias</td>
                        <td>1988</td>
                    </tr>
                </tbody>
            </table>
        </section>

        <section id="registrar">
            <h2>Registrar un libro nuevo (ejemplo visual)</h2>
            <p>
                En HTML podemos dibujar un formulario con campos y un botón, pero
                <strong>no puede guardar datos por sí solo</strong> porque no existe
                un servidor ni una base de datos detrás de esta página.
            </p>

            <form action="#" method="get">
                <p>
                    <label for="titulo">Título del libro:</label><br>
                    <input type="text" id="titulo" name="titulo" placeholder="Ej: Álgebra lineal aplicada">
                </p>
                <p>
                    <label for="autor">Autor o autora:</label><br>
                    <input type="text" id="autor" name="autor" placeholder="Ej: Gabriela Soto">
                </p>
                <p>
                    <label for="area">Área temática:</label><br>
                    <select id="area" name="area">
                        <option value="MAT">Matemática</option>
                        <option value="COM">Computación</option>
                        <option value="DID">Didáctica</option>
                        <option value="CIE">Ciencias</option>
                    </select>
                </p>
                <p>
                    <label for="anio">Año de publicación:</label><br>
                    <input type="number" id="anio" name="anio" value="2024">
                </p>
                <p>
                    <button type="submit">Guardar libro (sin conexión a servidor)</button>
                </p>
            </form>
        </section>
    </main>

    <footer>
        <p>Diseño y Programación Web — Proyecto 01: Solo HTML (sin CSS ni JavaScript).</p>
    </footer>
</body>
</html>
```

### Explicación detallada de las etiquetas más importantes

| Etiqueta o atributo | ¿Para qué sirve? |
| :--- | :--- |
| `<!doctype html>` | Indica al navegador que este documento usa el estándar moderno **HTML5**. |
| `<html lang="es">` | Envuelve toda la página. `lang="es"` avisa que el idioma es español (clave para accesibilidad y lectores de pantalla). |
| `<head> ... </head>` | Contiene metadatos que no se ven dentro de la página: codificación de tildes (`charset="utf-8"`), adaptación a pantallas (`viewport`) y el título de la pestaña (`<title>`). |
| `<body> ... </body>` | Contiene todo el contenido visible en la ventana del navegador. |
| `<header>`, `<nav>`, `<main>`, `<section>`, `<footer>` | **Etiquetas semánticas**: dividen la página en encabezado, barra de navegación, contenido principal, secciones temáticas y pie de página. |
| `<h1>`, `<h2>`, `<p>` | Jerarquía de títulos (`h1` es el principal, `h2` los subtítulos de cada sección) y párrafos (`p`). |
| `<a href="#catalogo">` | Enlace interno. El símbolo `#` salta directamente al elemento que tenga `id="catalogo"`. |
| `<ul>` y `<li>` | Lista desordenada (*unordered list*) y cada uno de sus elementos (*list item*). |
| `<table>`, `<caption>`, `<thead>`, `<tbody>`, `<tr>`, `<th>`, `<td>` | Estructura de una tabla accesible: título descriptivo (`caption`), fila de encabezados (`thead` + `th scope="col"`), cuerpo de datos (`tbody`), filas (`tr`) y celdas (`td`). |
| `<form>`, `<label>`, `<input>`, `<select>`, `<button>` | Controles para capturar datos. El atributo `for="titulo"` del `<label>` se conecta con `id="titulo"` del `<input>` para mejorar la usabilidad; `name="titulo"` es el nombre con que el dato viajará al servidor. |

> [!TIP]
> **Comprobación del Proyecto 01 (hazlo antes de pasar al 02)**
> 1. Agrega una quinta fila `<tr>...</tr>` inventada dentro de `<tbody>`, guarda con **Ctrl + S** y recarga el navegador. ¿Cambió automáticamente el número **4** del resumen? *No*, porque ese texto fue escrito a mano.
> 2. Haz clic en el enlace **Registrar libro** del menú superior y verifica que la pantalla salta a la sección `id="registrar"`.
> 3. Identifica los tres problemas de esta versión: (1) apariencia muy básica, (2) datos fijos escritos manualmente y (3) un formulario que no guarda nada.

---

## 3. Proyecto 02: Mismo contenido, nueva presentación con CSS (`02_html_css`)

### ¿Qué cambió respecto al Proyecto 01?

**CSS** (*Cascading Style Sheets*, u Hojas de Estilo en Cascada) controla la apariencia visual: colores, tipografía, alineación, tamaños, márgenes, bordes y estado al pasar el cursor.

Si comparas `01_solo_html/index.html` con `02_html_css/index.html`, verás que la información de la biblioteca es **exactamente la misma**. Solo hicimos dos cambios en el HTML:

1. En el `<head>` agregamos una línea que vincula el archivo externo `estilos.css`:
   ```html
   <link rel="stylesheet" href="estilos.css">
   ```
2. A varias etiquetas les agregamos el atributo `class="..."` (por ejemplo `class="tarjeta"`, `class="insignia"`, `class="boton"`) para poder darles estilos específicos y reutilizables desde CSS.

> [!WARNING]
> **¡No confundas `class` en HTML/CSS con `class` en Python!**  
> En **Python (POO)**, `class Libro:` define un molde de objetos con atributos y métodos. En **HTML y CSS**, `class="tarjeta"` es simplemente una **etiqueta de agrupación visual**: sirve para decirle a CSS *"aplica este mismo diseño a todos los elementos que lleven el nombre `tarjeta`"*. Un mismo nombre de clase CSS puede repetirse en tantos elementos HTML como quieras.

**Pasos para probarlo:**
1. Abre `02_html_css\index.html` con doble clic en tu navegador (deja abierta también la pestaña del Proyecto 01 para compararlas lado a lado).
2. Abre `02_html_css/estilos.css` en VS Code.
3. Pasa el cursor sobre los enlaces del encabezado o sobre el botón **Guardar libro** para notar el cambio de color (`:hover`).

### Anatomía de una regla CSS y el modelo de caja

Toda regla CSS tiene tres partes: un **selector** (a qué elementos afecta), una o más **propiedades** (qué característica visual cambiamos) y sus **valores**:

```css
.tarjeta {                     /* Selector de clase (lleva punto al inicio) */
    background-color: #ffffff; /* Propiedad: valor; */
    padding: 22px;             /* Espacio interior entre borde y contenido */
    margin: 22px 0;            /* Espacio exterior arriba/abajo y lados */
}
```

Para entender los espaciados en CSS, recuerda que el navegador dibuja cada elemento HTML como una **caja rectangular** con cuatro capas concéntricas:

```text
+-------------------------------------------------------------------+
|  margin  (margen exterior: separa esta caja de las demás)         |
|  +=============================================================+  |
|  |  border  (borde visible: ej. 1px solid #cfdce0)             |  |
|  |  +-------------------------------------------------------+  |  |
|  |  |  padding  (relleno interior: aire entre borde y texto)|  |  |
|  |  |  +-------------------------------------------------+  |  |  |
|  |  |  |                    CONTENIDO                    |  |  |  |
|  |  |  |        (texto, tabla, imagen o formulario)      |  |  |  |
|  |  |  +-------------------------------------------------+  |  |  |
|  |  +-------------------------------------------------------+  |  |
|  +=============================================================+  |
+-------------------------------------------------------------------+
```

### Código completo de `02_html_css/estilos.css`

```css
/* 1. Regla global para que el ancho incluya relleno (padding) y borde. */
* {
    box-sizing: border-box;
}

/* 2. Estilos generales del cuerpo del documento. */
body {
    margin: 0;
    font-family: "Segoe UI", Arial, sans-serif;
    color: #1f2d36;
    background-color: #f0f6f8;
    line-height: 1.6;
}

/* 3. Contenedor centrado con ancho máximo para facilitar la lectura. */
.contenedor {
    max-width: 880px;
    margin: 0 auto;
    padding: 0 20px;
}

/* 4. Encabezado principal. */
.encabezado {
    background-color: #174b68;
    color: #ffffff;
    padding: 28px 0 22px 0;
    border-bottom: 4px solid #087f8c;
}

.etiqueta-curso {
    margin: 0 0 6px 0;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #cde7ec;
}

.encabezado h1 {
    margin: 0 0 8px 0;
    font-size: 2rem;
}

.subtitulo {
    margin: 0 0 18px 0;
    color: #e6f2f5;
}

/* 5. Barra de navegación dentro del encabezado. */
.navegacion a {
    display: inline-block;
    color: #ffffff;
    text-decoration: none;
    background-color: #087f8c;
    padding: 7px 14px;
    margin: 0 8px 8px 0;
    border-radius: 5px;
    font-weight: 600;
}

.navegacion a:hover,
.navegacion a:focus-visible {
    background-color: #065f69;
    outline: 2px solid #ffffff;
    outline-offset: 2px;
}

/* 6. Tarjetas blancas para separar visualmente cada sección. */
.tarjeta {
    background-color: #ffffff;
    border: 1px solid #cfdce0;
    border-radius: 8px;
    padding: 22px;
    margin: 22px 0;
}

.tarjeta h2 {
    margin-top: 0;
    color: #174b68;
    border-bottom: 2px solid #e1eef1;
    padding-bottom: 8px;
}

/* 7. Lista horizontal de áreas e insignias (etiquetas visuales). */
.lista-areas {
    list-style: none;
    padding: 0;
    margin: 12px 0 0 0;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.insignia {
    display: inline-block;
    background-color: #e1eef1;
    color: #174b68;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.88rem;
    font-weight: 600;
}

.resumen {
    background-color: #f4f9fa;
    border-left: 4px solid #087f8c;
    padding: 10px 14px;
    margin-bottom: 16px;
}

/* 8. Tabla adaptable y legible. */
.tabla-contenedor {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
}

caption {
    text-align: left;
    font-weight: 600;
    color: #4b5860;
    margin-bottom: 8px;
}

th,
td {
    border: 1px solid #cfdce0;
    padding: 10px 12px;
    text-align: left;
}

th {
    background-color: #e1eef1;
    color: #174b68;
}

tbody tr:nth-child(even) {
    background-color: #f9fbfc;
}

/* 9. Formulario y nota aclaratoria. */
.nota-estatica {
    background-color: #fff8e6;
    border-left: 4px solid #d4940a;
    padding: 10px 14px;
    margin-bottom: 18px;
}

.formulario {
    max-width: 520px;
}

.campo {
    margin-bottom: 14px;
}

.campo label {
    display: block;
    font-weight: 600;
    margin-bottom: 5px;
    color: #174b68;
}

.campo input,
.campo select {
    width: 100%;
    padding: 9px 11px;
    border: 1px solid #9db2ba;
    border-radius: 5px;
    font-size: 1rem;
    font-family: inherit;
    background-color: #ffffff;
}

.campo input:focus,
.campo select:focus {
    outline: 2px solid #087f8c;
    border-color: #087f8c;
}

.boton {
    background-color: #174b68;
    color: #ffffff;
    border: none;
    padding: 11px 18px;
    border-radius: 5px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
}

.boton:hover,
.boton:focus-visible {
    background-color: #087f8c;
    outline: 2px solid #174b68;
    outline-offset: 2px;
}

/* 10. Pie de página. */
.pie {
    color: #4b5860;
    font-size: 0.9rem;
    padding: 10px 0 28px 0;
}
```

### Explicación de los selectores y propiedades clave de CSS

| Selector o propiedad | Qué significa en palabras sencillas |
| :--- | :--- |
| `* { box-sizing: border-box; }` | El asterisco selecciona *todos* los elementos. `border-box` hace que un campo con `width: 100%` no se salga de su caja al agregarle `padding` y borde. |
| `body`, `table`, `th, td` | **Selectores de etiqueta**: afectan a todas las etiquetas de ese tipo. La coma en `th, td` aplica la misma regla a ambos. |
| `.contenedor`, `.tarjeta`, `.boton` | **Selectores de clase**: el punto inicial busca elementos HTML con `class="contenedor"`, `class="tarjeta"`, etc. |
| `.navegacion a` | **Selector descendiente**: selecciona solo los enlaces (`a`) que están *dentro* de un elemento con clase `navegacion`. |
| `:hover`, `:focus-visible` | **Pseudo-clases de estado**: activan un estilo cuando el usuario pasa el ratón (`hover`) o navega con la tecla `Tab` (`focus-visible`, esencial para accesibilidad). |
| `tbody tr:nth-child(even)` | Colorea suavemente las filas pares de la tabla (efecto cebra) para facilitar la lectura horizontal. |
| `max-width: 880px; margin: 0 auto;` | Limita el ancho máximo a 880 píxeles y reparte el espacio sobrante por igual a izquierda y derecha (`auto`), centrando la página. |
| `display: flex; flex-wrap: wrap;` | Coloca las áreas en una fila horizontal y permite que bajen a una segunda línea si la pantalla es angosta (diseño adaptable). |
| `border-collapse: collapse;` | Une los bordes de celdas vecinas en una sola línea fina en lugar de bordes dobles. |
| `overflow-x: auto;` | Permite deslizar la tabla hacia los lados en celulares sin romper el ancho de la página. |

> [!TIP]
> **Comprobación del Proyecto 02 (experimenta con CSS)**
> 1. En `02_html_css/estilos.css`, cambia el color de `.encabezado` de `#174b68` a `#1e6b34` (verde oscuro). Guarda (**Ctrl + S**) y recarga (**F5**). ¿Cambió alguna letra del archivo `index.html`? *No.*
> 2. Vuelve al color original `#174b68`.
> 3. Observa qué sigue sin resolverse: aunque la página ahora luce clara y ordenada, **sigue siendo estática**. Si intentas agregar un libro, no se guarda en ninguna base de datos. Para eso necesitamos **Django**.

---

## 4. Proyecto 03: Aplicación web dinámica con Django y SQLite (`03_app_django`)

### 4.1. ¿Qué es Django y cómo funciona su arquitectura (MVT)?

Hasta aquí el navegador abría archivos fijos directamente desde tu disco. Ahora incorporaremos un **servidor web en Python** usando el framework **Django**.

Un **framework** entrega herramientas listas y una forma ordenada de separar responsabilidades. Django sigue el patrón **MVT** (**M**odelo — **V**ista — **T**emplate/Plantilla):

```mermaid
flowchart LR
    NAV["1. Navegador
    Envía petición GET o POST"]
    URLS["2. Rutas (urls.py)
    Busca qué función atiende la URL"]
    VIEWS["3. Vista (views.py)
    Lógica Python: valida, filtra o guarda"]
    MOD["4a. Modelo (models.py)
    ORM de Django"]
    DB[("db.sqlite3
    Base de datos SQLite")]
    TPL["4b. Plantilla (inicio.html)
    Mezcla datos + HTML + CSS"]

    NAV -->|"Petición HTTP"| URLS
    URLS -->|"Llama a inicio() o eliminar_libro()"| VIEWS
    VIEWS <-->|"Consultas y guardado"| MOD
    MOD <-->|"SQL automático"| DB
    VIEWS -->|"Diccionario contexto"| TPL
    TPL -->|"5. Respuesta HTML final (+ estilos.css)"| NAV
```

> [!NOTE]
> **Conexión con lo que ya sabes de Python y SQLite**
> - Antes escribías consultas SQL a mano con el módulo `sqlite3`. En Django, defines una **clase Python** (`class Libro`) y el **ORM** (*Object-Relational Mapper*) traduce automáticamente tus instrucciones de Python a consultas SQL sobre `db.sqlite3`.
> - Antes creabas ventanas de escritorio con **Tkinter** que solo funcionaban en tu computador. Ahora la interfaz se dibuja en un navegador con **HTML + CSS** (exactamente el mismo diseño del Proyecto 02) y el servidor Python responde a las peticiones.

#### Flujo paso a paso al guardar un libro nuevo (patrón Post / Redirect / Get)

```mermaid
sequenceDiagram
    actor Est as Estudiante (Navegador)
    participant URL as urls.py
    participant View as views.py (inicio)
    participant Form as forms.py (LibroForm)
    participant DB as models.py / db.sqlite3
    participant Tpl as templates/inicio.html

    Est->>URL: 1. POST / (título, autor, área, año + csrf_token)
    URL->>View: 2. Enruta hacia inicio(request)
    View->>Form: 3. LibroForm(request.POST) -> is_valid()
    alt Datos válidos (incluyendo clean_anio)
        Form->>DB: 4a. formulario.save() -> INSERT INTO catalogo_libro
        View-->>Est: 5a. Redirección HTTP 302 a "/" + mensaje de éxito
        Est->>URL: 6a. GET / (recarga limpia)
        URL->>View: 7a. inicio(request) consulta Libro.objects.all()
        View->>Tpl: 8a. render(request, "catalogo/inicio.html", contexto)
        Tpl-->>Est: 9a. Página HTML actualizada con el libro nuevo
    else Datos inválidos (ej. título vacío o año 1800)
        View->>Tpl: 4b. render() enviando formulario con errores
        Tpl-->>Est: 5b. Página HTML con mensajes rojos y datos conservados
    end
```

---

### 4.2. Mapa completo de archivos de `03_app_django`

No hay ningún archivo misterioso en este proyecto. Esta es su estructura completa y cómo se conectan las piezas entre sí:

```text
03_app_django/
    manage.py                          <- Herramienta para ejecutar comandos de Django
    requirements.txt                   <- Lista de librerías necesarias (solo Django)
    db.sqlite3                         <- Se crea automáticamente al ejecutar migrate
    biblioteca_config/                 <- Configuración global del proyecto
        settings.py                    <- Ajustes: apps, SQLite, idioma, plantillas, CSS
        urls.py                        <- Rutas raíz del sitio (/admin/ y catálogo)
        wsgi.py                        <- Punto de entrada para servidores web
    catalogo/                          <- Nuestra aplicación "Biblioteca de Aula"
        models.py                      <- Clase Libro (estructura de la tabla SQLite)
        forms.py                       <- Clase LibroForm (formulario y validación)
        views.py                       <- Funciones inicio() y eliminar_libro()
        urls.py                        <- Rutas propias del catálogo
        admin.py                       <- Clase LibroAdmin (panel administrativo)
        apps.py                        <- Nombre y configuración de la app
        tests.py                       <- Pruebas automáticas de verificación
        migrations/0001_initial.py     <- Instrucciones para crear la tabla Libro
        static/catalogo/estilos.css    <- Misma hoja CSS del Proyecto 02 (evolucionada)
        templates/catalogo/inicio.html <- Misma página HTML convertida en plantilla Django
```

```mermaid
flowchart TD
    SET["biblioteca_config/settings.py
    Registra app 'catalogo', SQLite y static"]
    RURL["biblioteca_config/urls.py
    /admin/ y '' -> include('catalogo.urls')"]
    CURL["catalogo/urls.py
    '' -> inicio y 'eliminar/id/' -> eliminar_libro"]
    VIEW["catalogo/views.py
    inicio() y eliminar_libro()"]
    FORM["catalogo/forms.py
    LibroForm + clean_anio()"]
    MOD["catalogo/models.py
    class Libro(models.Model)"]
    MIG["migrations/0001_initial.py
    Crea tabla catalogo_libro"]
    ADM["catalogo/admin.py
    LibroAdmin (/admin/)"]
    TPL["templates/catalogo/inicio.html
    Plantilla HTML + DTL"]
    CSS["static/catalogo/estilos.css
    Estilos visuales"]

    SET --> RURL
    SET --> MOD
    RURL --> CURL
    RURL --> ADM
    CURL --> VIEW
    VIEW --> FORM
    VIEW --> MOD
    VIEW --> TPL
    FORM --> MOD
    ADM --> MOD
    MOD --> MIG
    TPL --> CSS
```

---

### 4.3. Puesta en marcha paso a paso en Windows (VS Code + PowerShell)

Sigue **exactamente** estos pasos en orden. No te saltes ninguno:

1. En VS Code, abre la carpeta **`03_app_django`** (**Archivo > Abrir carpeta**). Verifica en el panel izquierdo que el archivo `manage.py` esté directamente visible en la raíz.
2. Abre una terminal en VS Code: menú **Terminal > Nueva terminal**.
3. Ejecuta estos comandos **uno por uno** (presiona Enter después de cada línea y espera a que termine sin errores):

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

4. Cuando la terminal muestre `Starting development server at http://127.0.0.1:8000/`, abre tu navegador y entra a: **`http://127.0.0.1:8000/`**.
5. Para **detener el servidor**, haz clic dentro de la terminal de VS Code y presiona **`Ctrl + C`**.

| Comando | ¿Qué hace exactamente? |
| :--- | :--- |
| `py -m venv .venv` | Crea un **entorno virtual** aislado en la carpeta `.venv` para instalar librerías solo para este proyecto. |
| `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` | Instala Django dentro de `.venv` sin necesidad de activar scripts de PowerShell (evita bloqueos de permisos en Windows). |
| `... manage.py migrate` | Lee los archivos de `migrations/` y crea físicamente el archivo `db.sqlite3` con todas las tablas necesarias (incluyendo `catalogo_libro`). |
| `... manage.py runserver` | Enciende un servidor web de prueba en tu propio computador (`127.0.0.1` significa "este mismo computador", puerto `8000`). |
| `... manage.py createsuperuser` | *(Opcional)* Crea un usuario administrador para entrar a `http://127.0.0.1:8000/admin/`. |

---

### 4.4. Explicación detallada y sencilla de cada archivo, clase y librería de Django

A continuación revisaremos cada archivo importante del Proyecto 03 explicando **cada importación, clase, método y concepto nuevo** sin asumir que ya los conoces.

#### A. `biblioteca_config/settings.py`: el tablero de control

Este archivo configura todo el proyecto. Sus piezas más importantes son:

- `from pathlib import Path`: librería estándar de Python para manejar rutas de carpetas sin importar si usas Windows (`\`) o Linux (`/`). Con `BASE_DIR = Path(__file__).resolve().parent.parent` obtenemos automáticamente la carpeta donde está `manage.py`.
- `DEBUG = True`: muestra páginas de error detalladas mientras programamos (en un sitio publicado en Internet debe ir en `False`).
- `INSTALLED_APPS`: lista de módulos activos. Incluye aplicaciones integradas de Django (`admin`, `auth`, `sessions`, `messages`, `staticfiles`) y al final nuestra propia app `"catalogo"`. **Si olvidas registrar tu app aquí, Django no encontrará sus modelos ni sus plantillas.**
- `MIDDLEWARE`: capas de seguridad y servicio que se ejecutan en cada petición (por ejemplo, `CsrfViewMiddleware` protege los formularios contra envíos falsificados).
- `TEMPLATES` con `"APP_DIRS": True`: indica a Django que busque plantillas HTML dentro de la carpeta `templates/` de cada aplicación instalada.
- `DATABASES`: usa el motor `django.db.backends.sqlite3` y guarda el archivo en `BASE_DIR / "db.sqlite3"`.
- `LANGUAGE_CODE = "es-cl"` y `TIME_ZONE = "America/Santiago"`: configura mensajes de validación y fechas en español de Chile.
- `STATIC_URL = "static/"`: ruta base para servir archivos estáticos como `estilos.css`.

#### B. `catalogo/models.py`: la clase `Libro` y la base de datos

```python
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
```

**¿Qué significa cada línea nueva?**

1. `from django.db import models`: importa el módulo `models` de Django, que contiene la clase base `Model` y los tipos de columnas (`CharField`, `IntegerField`, etc.).
2. `class Libro(models.Model):`: aplica **herencia** de POO. Al escribir `(models.Model)` entre paréntesis, nuestra clase `Libro` hereda superpoderes de Django: sabe guardarse en SQLite (`.save()`), borrarse (`.delete()`) y consultarse (`Libro.objects.all()`), y Django le crea automáticamente una columna `id` autoincremental.
3. `AREAS = [("MAT", "Matemática"), ...]`: es una lista de tuplas. El primer elemento (`"MAT"`) es el código corto que se guarda en SQLite; el segundo (`"Matemática"`) es el texto amigable que ve la persona usuaria.
4. `models.CharField(..., max_length=120)`: columna de texto con largo máximo obligatorio. El primer texto entre comillas (`"Título del libro"`) es el nombre legible (`verbose_name`) que aparecerá en formularios y en el panel admin.
5. `choices=AREAS, default="MAT"`: restringe el campo a las 4 áreas válidas (en HTML Django lo dibuja automáticamente como una lista desplegable `<select>`) y fija un valor inicial.
6. `models.IntegerField(...)`: columna para números enteros (como el año `2024`).
7. `models.DateTimeField(..., auto_now_add=True)`: columna de fecha y hora que Django completa automáticamente en el instante en que se crea el registro.
8. `class Meta:`: subclase interna de configuración para el modelo. `ordering = ["titulo"]` hace que toda consulta devuelva los libros ordenados alfabéticamente por título.
9. `def __str__(self):`: método especial de Python que define cómo se muestra un objeto `Libro` como texto (por ejemplo, en el panel `/admin/` o en la consola).

> [!NOTE]
> **¿Por qué existe `catalogo/migrations/0001_initial.py`?**  
> Escribir `class Libro` en Python todavía **no** crea la tabla en SQLite. Para eso existen dos pasos:
> 1. `manage.py makemigrations`: inspecciona tus modelos y genera un archivo Python de instrucciones (`0001_initial.py`) que describe qué tabla y columnas crear. *(En este proyecto ya viene creado para ti).*
> 2. `manage.py migrate`: ejecuta esas instrucciones sobre `db.sqlite3` creando la tabla `catalogo_libro`.
>
> Si más adelante agregas un campo nuevo a `Libro` (por ejemplo, `editorial`), deberás ejecutar ambos comandos otra vez.

```mermaid
flowchart LR
    A["1. models.py
    Define class Libro"] -->|"manage.py makemigrations"| B["2. migrations/0001_initial.py
    Plan de cambios de estructura"]
    B -->|"manage.py migrate"| C[("3. db.sqlite3
    Tabla catalogo_libro creada")]
```

#### C. `catalogo/forms.py`: la clase `LibroForm` y la validación en el servidor

```python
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
```

**¿Qué significa cada pieza nueva?**

- `from django import forms`: importa el sistema de formularios de Django.
- `from .models import Libro`: el punto delante de `models` es una **importación relativa**: significa *"busca `models.py` dentro de esta misma carpeta `catalogo`"*.
- `class LibroForm(forms.ModelForm):`: hereda de `ModelForm`, una clase de Django que genera automáticamente los campos HTML y las validaciones básicas (campos obligatorios, largo máximo, tipo número) leyendo directamente el modelo `Libro`.
- `fields = ["titulo", "autor", "area", "anio"]`: define exactamente qué columnas puede llenar el usuario (dejamos fuera `creado_en`, porque ese dato lo asigna el servidor automáticamente).
- `widgets`: permite elegir el control HTML de cada campo (`TextInput`, `Select`, `NumberInput`) y pasar atributos HTML mediante el diccionario `attrs` (por ejemplo `placeholder`).
- `def clean_anio(self):`: en Django, cualquier método llamado `clean_<nombre_del_campo>` se ejecuta automáticamente durante `formulario.is_valid()`. Lee el valor ya convertido a entero desde `self.cleaned_data["anio"]` y, si está fuera del rango 1900–2030, lanza `forms.ValidationError(...)`. Así garantizamos que **el servidor siempre valida los datos**, sin depender de JavaScript.

#### D. `catalogo/views.py`: las vistas `inicio` y `eliminar_libro`

En Django, una **vista** es una función de Python que recibe una petición web (`request`) y devuelve una respuesta (`HttpResponse`, normalmente una página HTML o una redirección).

```python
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
```

**Desglose paso a paso de lo nuevo en `views.py`:**

1. **Librerías importadas:**
   - `messages` (`django.contrib.messages`): permite enviar avisos de una sola vez al navegador (`messages.success`, `messages.info`) que desaparecen al recargar la página.
   - `render`: toma una plantilla HTML y un diccionario de datos (`contexto`), los combina y devuelve el HTML listo para el navegador.
   - `redirect`: indica al navegador que abra otra dirección (por ejemplo, volver a la ruta con nombre `"inicio"`).
   - `get_object_or_404`: busca un registro en SQLite; si ese `id` no existe, responde limpiamente con un error HTTP **404 (No encontrado)** en lugar de romper el servidor.
   - `@require_POST`: es un **decorador** de Python. Puesto encima de `def eliminar_libro`, exige que solo se pueda eliminar un libro mediante una petición `POST` (desde un formulario protegido), bloqueando intentos por enlace simple `GET`.
2. **¿Qué es `request`?** Es un objeto de tipo `HttpRequest` que Django crea automáticamente para cada visita. Contiene, entre otras cosas:
   - `request.method`: vale `"GET"` cuando el usuario abre o filtra la página, y `"POST"` cuando presiona el botón de enviar un formulario.
   - `request.POST`: diccionario con los campos que escribió la persona en el formulario.
   - `request.GET`: diccionario con los parámetros escritos en la URL después del signo `?`, por ejemplo `/?area=MAT`. Usamos `.get("area", "")` para obtener cadena vacía si no hay filtro.
3. **¿Por qué hacemos `return redirect("inicio")` después de `formulario.save()`?**  
   Este patrón se llama **Post/Redirect/Get (PRG)**. Evita que, si el usuario presiona F5 justo después de guardar, el navegador vuelva a enviar el formulario y duplique el libro. Si el formulario *tiene errores*, NO redirigimos: continuamos al `render(...)` para mostrar la página con los errores escritos bajo cada campo y sin borrar lo que el usuario ya tipeó.
4. **Consultas al ORM comparadas con el SQL que ya conoces:**

| Instrucción ORM de Django (Python) | Equivalente aproximado en SQL (SQLite) |
| :--- | :--- |
| `Libro.objects.all()` | `SELECT * FROM catalogo_libro ORDER BY titulo;` |
| `Libro.objects.filter(area="MAT")` | `SELECT * FROM catalogo_libro WHERE area = 'MAT' ORDER BY titulo;` |
| `Libro.objects.count()` | `SELECT COUNT(*) FROM catalogo_libro;` |
| `formulario.save()` | `INSERT INTO catalogo_libro (...) VALUES (...);` |
| `libro.delete()` | `DELETE FROM catalogo_libro WHERE id = ...;` |

#### E. `biblioteca_config/urls.py` y `catalogo/urls.py`: conectar direcciones con vistas

```python
# biblioteca_config/urls.py
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("catalogo.urls")),
]
```

```python
# catalogo/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("eliminar/<int:libro_id>/", views.eliminar_libro, name="eliminar_libro"),
]
```

- `urlpatterns`: lista obligatoria donde Django busca qué dirección corresponde a qué vista.
- `path(ruta, vista, name=...)`: asocia un texto de dirección con una función de `views.py`. Darle un `name` (como `"inicio"`) permite referirse a la ruta por su nombre desde Python (`redirect("inicio")`) y desde HTML (`{% url 'inicio' %}`) sin repetir direcciones a mano.
- `include("catalogo.urls")`: delega las rutas a nuestra aplicación `catalogo` para mantener el proyecto ordenado.
- `<int:libro_id>`: **parámetro dinámico en la URL**. Si alguien envía un formulario a `/eliminar/3/`, Django extrae el número entero `3` y lo entrega automáticamente como argumento `libro_id=3` a la función `eliminar_libro(request, libro_id)`.

#### F. `catalogo/templates/catalogo/inicio.html`: la plantilla Django (DTL)

Observa cómo esta plantilla parte del **mismo HTML del Proyecto 02**, pero reemplaza las filas escritas a mano por **etiquetas del Lenguaje de Plantillas de Django (DTL)**. Todo se procesa en Python dentro del servidor: el navegador recibe HTML normal y corriente.

```html
{% load static %}
<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Biblioteca de Aula — Aplicación Django</title>
    <!-- Django resuelve la ruta al archivo CSS dentro de static/catalogo/ -->
    <link rel="stylesheet" href="{% static 'catalogo/estilos.css' %}">
</head>
<body>
    <header class="encabezado">
        <div class="contenedor">
            <p class="etiqueta-curso">Universidad de Los Lagos — Ejemplo 03 (Django + SQLite)</p>
            <h1>Biblioteca de Aula</h1>
            <p class="subtitulo">
                Catálogo dinámico conectado a una base de datos SQLite en Python (sin JavaScript).
            </p>
            <nav class="navegacion" aria-label="Navegación principal">
                <a href="#acerca">Acerca de</a>
                <a href="#catalogo">Catálogo</a>
                <a href="#registrar">Registrar libro</a>
                <a href="/admin/">Panel Admin</a>
            </nav>
        </div>
    </header>

    <main class="contenedor">
        <!-- Mensajes temporales que envía la vista tras guardar o eliminar -->
        {% if messages %}
            {% for mensaje in messages %}
                <div class="mensaje {{ mensaje.tags }}" role="status">
                    {{ mensaje }}
                </div>
            {% endfor %}
        {% endif %}

        <section id="acerca" class="tarjeta">
            <h2>¿Qué cambió en este proyecto?</h2>
            <p>
                Conservamos la estructura HTML del Proyecto 01 y los estilos CSS del Proyecto 02,
                pero ahora <strong>Django</strong> genera las filas de la tabla leyendo la base de
                datos <code>db.sqlite3</code> y guarda los libros que envíes desde el formulario.
            </p>
            <p>Distribución actual del catálogo (calculada en Python):</p>
            <ul class="lista-areas">
                {% for item in resumen_areas %}
                    <li>
                        <span class="insignia">{{ item.nombre }}: {{ item.cantidad }}</span>
                    </li>
                {% endfor %}
            </ul>
        </section>

        <section id="catalogo" class="tarjeta">
            <h2>Catálogo de libros</h2>
            <p class="resumen">
                Total de libros guardados en SQLite: <strong>{{ total_general }}</strong>
                {% if area_seleccionada %}
                    (mostrando filtro activo: <strong>{{ libros|length }}</strong>).
                {% endif %}
            </p>

            <!-- Filtros usando enlaces HTTP GET simples (cero JavaScript) -->
            <div class="filtros" aria-label="Filtrar libros por área">
                <a href="{% url 'inicio' %}#catalogo"
                   class="filtro-enlace {% if not area_seleccionada %}filtro-activo{% endif %}">
                    Todas ({{ total_general }})
                </a>
                {% for item in resumen_areas %}
                    <a href="{% url 'inicio' %}?area={{ item.codigo }}#catalogo"
                       class="filtro-enlace {% if area_seleccionada == item.codigo %}filtro-activo{% endif %}">
                        {{ item.nombre }} ({{ item.cantidad }})
                    </a>
                {% endfor %}
            </div>

            <div class="tabla-contenedor">
                <table>
                    <caption>Libros consultados en tiempo real desde la base de datos</caption>
                    <thead>
                        <tr>
                            <th scope="col">Título</th>
                            <th scope="col">Autor o autora</th>
                            <th scope="col">Área</th>
                            <th scope="col">Año</th>
                            <th scope="col">Acción</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for libro in libros %}
                            <tr>
                                <td>{{ libro.titulo }}</td>
                                <td>{{ libro.autor }}</td>
                                <td><span class="insignia">{{ libro.get_area_display }}</span></td>
                                <td>{{ libro.anio }}</td>
                                <td>
                                    <form action="{% url 'eliminar_libro' libro.id %}" method="post">
                                        {% csrf_token %}
                                        <button type="submit" class="boton-eliminar">Eliminar</button>
                                    </form>
                                </td>
                            </tr>
                        {% empty %}
                            <tr>
                                <td colspan="5" class="estado-vacio">
                                    Todavía no hay libros para mostrar en esta vista.
                                    Agrega el primero en el formulario de abajo.
                                </td>
                            </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        </section>

        <section id="registrar" class="tarjeta">
            <h2>Registrar un libro nuevo</h2>
            <p>
                Completa los campos y presiona <strong>Guardar libro</strong>. Django validará
                los datos en el servidor y los guardará en <code>db.sqlite3</code>.
            </p>

            <form action="{% url 'inicio' %}#registrar" method="post" class="formulario" novalidate>
                {% csrf_token %}
                {{ formulario.non_field_errors }}

                {% for campo in formulario %}
                    <div class="campo">
                        {{ campo.label_tag }}
                        {{ campo }}
                        {{ campo.errors }}
                    </div>
                {% endfor %}

                <button type="submit" class="boton">Guardar libro</button>
            </form>
        </section>
    </main>

    <footer class="pie">
        <div class="contenedor">
            <p>Diseño y Programación Web — Proyecto 03: Django + SQLite + HTML + CSS (sin JavaScript).</p>
        </div>
    </footer>
</body>
</html>
```

**Las dos sintaxis nuevas de Django dentro de HTML:**

- **Doble llave `{{ ... }}`**: imprime el valor de una variable enviada en el diccionario `contexto` (por ejemplo `{{ total_general }}` o `{{ libro.titulo }}`). También admite filtros sencillos como `{{ libros|length }}` para contar cuántos libros se muestran.
- **Llave con porcentaje `{% ... %}`**: ejecuta una instrucción de control o herramienta de plantilla:
  - `{% load static %}` y `{% static 'catalogo/estilos.css' %}`: carga la hoja de estilos desde `catalogo/static/catalogo/estilos.css`. Es la misma hoja del Proyecto 02 más 5 clases pequeñas al final para mensajes, filtros, botón eliminar y errores.
  - `{% csrf_token %}`: inserta un campo oculto con un código único de seguridad (*Cross-Site Request Forgery*). **Todo `<form method="post">` en Django debe llevarlo**; si falta, Django rechaza el envío con error 403.
  - `{% for libro in libros %} ... {% empty %} ... {% endfor %}`: recorre los libros devueltos por SQLite y crea una fila `<tr>` por cada uno. Si la consulta está vacía, muestra automáticamente el bloque `{% empty %}` en vez de dejar una tabla en blanco.
  - `{{ libro.get_area_display }}`: método que Django crea automáticamente para cualquier campo con `choices`. Convierte el código guardado `"MAT"` en el texto legible `"Matemática"`.
  - `{% url 'eliminar_libro' libro.id %}`: genera automáticamente la dirección correcta (`/eliminar/1/`, `/eliminar/2/`, etc.) a partir del `name` definido en `urls.py`.
  - `novalidate` en el `<form>`: desactiva solo el globito básico del navegador para que puedas ver en acción los mensajes de error generados por Python (`{{ campo.errors }}`).

#### G. `catalogo/admin.py`: el panel administrativo automático

```python
from django.contrib import admin
from .models import Libro


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    """Personaliza cómo se visualizan y buscan los libros en el panel admin."""

    list_display = ("titulo", "autor", "area", "anio", "creado_en")
    list_filter = ("area", "anio")
    search_fields = ("titulo", "autor")
```

- `@admin.register(Libro)`: decorador que registra el modelo `Libro` dentro del panel administrativo incluido por Django (`/admin/`).
- `class LibroAdmin(admin.ModelAdmin):`: hereda de `ModelAdmin` para personalizar cómo se ven los registros: columnas visibles (`list_display`), barra lateral de filtros (`list_filter`) y buscador por texto (`search_fields`).
- **Conexión directa con tu proyecto individual:** en el sistema de horarios docentes usarás este mismo panel para administrar cuentas y asignaciones.

#### H. `catalogo/tests.py`: cómo verificar que todo funciona

Django incluye la clase `TestCase` y un navegador simulado (`self.client`) para comprobar automáticamente que la aplicación responde bien, guarda en una base temporal de prueba, rechaza años fuera de rango, filtra por área, bloquea borrados por `GET` y exige CSRF. Puedes ejecutar las 7 pruebas con:

```powershell
.\.venv\Scripts\python.exe manage.py test catalogo
```

---

### 4.5. Glosario rápido de clases, librerías y herramientas vistas en Django

| Elemento | Dónde aparece | Explicación sencilla |
| :--- | :--- | :--- |
| `models.Model` | `models.py` | Clase base de Django. Al heredar de ella, tu clase Python se convierte en una tabla de SQLite. |
| `CharField`, `IntegerField`, `DateTimeField` | `models.py` | Tipos de columnas del modelo: texto con límite, número entero y fecha/hora. |
| `choices` y `get_<campo>_display` | `models.py` / HTML | Restringe un campo a opciones predefinidas y traduce el código interno (`MAT`) al texto legible (`Matemática`). |
| `forms.ModelForm` | `forms.py` | Clase base que construye y valida un formulario HTML automáticamente a partir de un modelo. |
| `forms.ValidationError` | `forms.py` | Excepción que detiene el guardado y muestra un mensaje de error claro bajo el campo correspondiente. |
| `request` (`HttpRequest`) | `views.py` | Objeto que contiene toda la información que envió el navegador (`method`, `GET`, `POST`). |
| `render(request, tpl, ctx)` | `views.py` | Combina una plantilla HTML con un diccionario de datos (`ctx`) y devuelve la página final. |
| `redirect("inicio")` | `views.py` | Redirige al navegador a otra ruta tras guardar o borrar (patrón Post/Redirect/Get). |
| `get_object_or_404` | `views.py` | Busca un registro por condición; si no existe, devuelve error 404 en vez de fallar. |
| `messages` | `views.py` / HTML | Sistema integrado de avisos temporales (éxito, información o error) tras una acción. |
| `@require_POST` | `views.py` | Decorador que solo permite ejecutar la vista si la petición llega por método `POST`. |
| `path` e `include` | `urls.py` | Asocian direcciones URL a vistas y conectan las rutas de una app con el proyecto principal. |
| `admin.ModelAdmin` | `admin.py` | Clase que configura columnas, filtros y búsqueda del modelo en el panel `/admin/`. |
| `{% csrf_token %}` | `inicio.html` | Token obligatorio de seguridad en formularios `POST` para prevenir envíos falsificados. |
| `{% load static %}` | `inicio.html` | Habilita `{% static '...' %}` para enlazar archivos CSS o imágenes locales. |
| `TestCase` y `reverse` | `tests.py` | Herramientas para escribir pruebas automáticas y resolver URLs por su nombre. |

---

## 5. ¿Por qué no usamos JavaScript? ¿Y qué papel cumplen librerías como Seaborn?

Al comenzar en desarrollo web surgen dos dudas muy comunes que vale la pena despejar por completo:

1. **¿Se necesita JavaScript para crear una aplicación web funcional?**  
   **No para un sitio web tradicional dirigido desde el servidor.** JavaScript se ejecuta dentro del navegador del usuario y sirve para interactividad instantánea sin recargar la página (por ejemplo, arrastrar tarjetas o actualizar un chat en vivo). Sin embargo, con **HTML + CSS + Django** ya puedes construir aplicaciones completas y útiles: formularios, validaciones seguras, filtros por enlaces `GET`, mensajes de confirmación, tablas dinámicas, inicio de sesión y paneles administrativos, con **cero líneas de JavaScript**.
2. **Python tiene librerías visuales como Seaborn o Matplotlib: ¿reemplazan a CSS?**  
   **No.** Es muy importante distinguir dos tipos de "diseño":
   - **CSS** diseña la **interfaz de la página web**: encabezados, botones, tipografía, tarjetas, tablas y adaptación a pantallas.
   - **Seaborn / Matplotlib** (en Python) generan **gráficos estadísticos de datos** (barras, histogramas, dispersión) como imágenes (`.png` o `.svg`).

```mermaid
flowchart LR
    subgraph Navegador ["En el navegador (sin JavaScript)"]
        HTML["HTML
        Estructura y contenido"]
        CSS["CSS
        Diseño de la interfaz
        (colores, cajas, botones)"]
    end
    subgraph Servidor ["En el servidor (Python)"]
        DJ["Django + SQLite
        Datos, lógica y validación"]
        SNS["Seaborn / Matplotlib (opcional)
        Gráficos estadísticos como imagen PNG"]
    end
    DJ -->|"Genera HTML"| HTML
    SNS -.->|"Imagen opcional via img src"| HTML
    CSS --> HTML
```

> [!NOTE]
> **Dato curioso para el futuro (opcional, NO requerido hoy): ¿se puede mostrar un gráfico de Seaborn en Django sin JavaScript?**  
> ¡Sí! Como Django corre en Python, una vista podría contar cuántos libros hay por área, dibujar un gráfico de barras con `seaborn` en memoria (usando `io.BytesIO`) y enviarlo al navegador como una imagen PNG:
>
> ```python
> # Ejemplo conceptual OPCIONAL (requiere instalar matplotlib y seaborn):
> # import io, matplotlib; matplotlib.use("Agg")
> # import matplotlib.pyplot as plt, seaborn as sns
> # from django.http import HttpResponse
> #
> # def grafico_areas(request):
> #     buffer = io.BytesIO()
> #     # Aquí Seaborn dibuja el gráfico usando los conteos de Libro.objects...
> #     plt.savefig(buffer, format="png", bbox_inches="tight")
> #     plt.close()
> #     return HttpResponse(buffer.getvalue(), content_type="image/png")
> ```
>
> Luego, en HTML bastaría escribir `<img src="/grafico-areas/" alt="Libros por área">` sin usar nada de JavaScript. En la clase de hoy **no** instalamos Seaborn para mantener el proyecto ligero, rápido y centrado en entender bien HTML, CSS y Django.

---

## 6. Guía práctica para la sesión de hoy y resolución de problemas

### Secuencia paso a paso para trabajar en clase

Sigue esta lista de verificación en orden. Marca cada punto solo cuando lo hayas comprobado en tu navegador:

- **Bloque 1 — Solo HTML (15 min):**
  - [ ] Abre `01_solo_html/index.html` en VS Code y en el navegador.
  - [ ] Identifica las etiquetas `<header>`, `<main>`, `<table>` y `<form>`.
  - [ ] Intenta llenar el formulario y confirma que los datos no se guardan.
- **Bloque 2 — HTML + CSS (20 min):**
  - [ ] Abre `02_html_css/index.html` en el navegador y compáralo con la pestaña del Proyecto 01.
  - [ ] Revisa la línea `<link rel="stylesheet" href="estilos.css">` y los atributos `class="..."`.
  - [ ] Edita un color o un `padding` en `02_html_css/estilos.css`, guarda (**Ctrl + S**) y recarga (**Ctrl + F5**).
- **Bloque 3 — Django + SQLite (45 min):**
  - [ ] Abre `03_app_django` en VS Code, crea `.venv`, instala `requirements.txt`, ejecuta `manage.py migrate` y `manage.py runserver`.
  - [ ] Entra a `http://127.0.0.1:8000/` y registra **3 libros** de distintas áreas (por ejemplo, los mismos del Proyecto 01).
  - [ ] Prueba la **validación del servidor**: intenta guardar un libro con año `1800` o título vacío y observa el mensaje rojo generado por `LibroForm`.
  - [ ] Prueba los **filtros por área** (Matemática, Computación, Todas) y observa cómo cambia la URL (`?area=MAT`).
  - [ ] **Comprobación de persistencia:** detén el servidor con **Ctrl + C**, vuelve a ejecutar `manage.py runserver`, recarga el navegador y confirma que tus libros siguen allí porque viven en `db.sqlite3`.
  - [ ] Prueba el botón **Eliminar** en un libro de prueba y comprueba el mensaje de confirmación.
  - [ ] *(Opcional)* Crea una cuenta con `manage.py createsuperuser` y revisa los registros en el panel `http://127.0.0.1:8000/admin/`.

### Ejercicios guiados de cierre

1. **Comprensión de datos:** explica con tus palabras dónde viven los libros en el Proyecto 01/02 y dónde viven en el Proyecto 03.
2. **Traza completa:** dibuja con flechas qué archivos se ejecutan (en orden) desde que haces clic en **Guardar libro** hasta que el libro nuevo aparece en la tabla.
3. **Modificación en `forms.py`:** cambia el rango permitido en `clean_anio` para aceptar años desde `1950` hasta `2026`, guarda el archivo y comprueba en el navegador que el año `1920` ahora es rechazado.
4. **Modificación en `estilos.css`:** en `03_app_django/catalogo/static/catalogo/estilos.css`, cambia el color de fondo de `.boton` a `#087f8c`, guarda y recarga con **Ctrl + F5**.

### Problemas frecuentes y cómo solucionarlos

| Problema o mensaje | Causa y solución inmediata |
| :--- | :--- |
| `No module named 'django'` | No estás usando el Python del entorno virtual. Ejecuta siempre con `.\.venv\Scripts\python.exe` y revisa que corriste `pip install -r requirements.txt`. |
| `can't open file 'manage.py'` | Tu terminal está en la carpeta equivocada. Abre específicamente la carpeta `03_app_django` en VS Code o muévete con `cd 03_app_django`. |
| `no such table: catalogo_libro` | Faltó crear las tablas en SQLite. Ejecuta `.\.venv\Scripts\python.exe manage.py migrate`. |
| `That port is already in use` | Ya hay otro servidor Django encendido en el puerto 8000. Detén el anterior con **Ctrl + C** o usa otro puerto: `manage.py runserver 8001` y entra a `http://127.0.0.1:8001/`. |
| `CSRF verification failed (403)` | Faltó `{% csrf_token %}` dentro del `<form method="post">` o la pestaña llevaba mucho tiempo abierta; recarga la página antes de reenviar. |
| Los cambios en CSS no se ven | El navegador guardó la versión antigua en caché. Guarda el archivo (**Ctrl + S**) y haz recarga forzada con **Ctrl + F5**. |
