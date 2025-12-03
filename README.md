# Blog Técnico — Tablas Hash

Este repositorio contiene un blog técnico estático sobre la estructura de datos **Tablas Hash**. Está implementado con HTML, CSS y JavaScript mínimo, y preparado para publicarse en GitHub Pages.

Contenido principal:
- `index.html` — página principal con índice de posts.
- `posts/` — tres posts iniciales:
  - `post1-introduccion-tablas-hash.html` — ¿Qué es una tabla hash?, conceptos clave y diagrama.
  - `post2-manejo-colisiones.html` — Encadenamiento vs Open Addressing (linear probing, quadratic, double hashing).
  - `post3-implementacion-operaciones.html` — put/get/delete y ejemplos.
- `assets/css/style.css` — estilos.
- `assets/js/main.js` — JS mínimo.
- `DEPLOY.md` — instrucciones para publicar en GitHub Pages.

Cómo usar (local):

1. Abrir `index.html` en el navegador (doble clic) o usar un servidor local (recomendado):

```powershell
# Windows PowerShell - sirve para ver el sitio localmente
# Con Python 3 instalado (opcional):
python -m http.server 8000
# luego abrir http://localhost:8000
```

2. Para publicar en GitHub Pages sigue `DEPLOY.md`. Resumen:
  - Inicializa git, añade el remoto de GitHub, sube a `main` y habilita Pages desde la configuración del repo.

Contribuciones y mejoras sugeridas:
- Añadir favicon y meta tags para SEO.
- Añadir navegación y paginación entre posts.
- Añadir ejemplos interactivos en JavaScript (pequeña implementación de tabla hash).

Licencia: contenido de ejemplo para uso académico.
