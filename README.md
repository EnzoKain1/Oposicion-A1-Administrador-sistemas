# Oposiciones de informática del Estado: A1, A2, C1 y C2

Aplicación web de estudio para cuatro oposiciones de la Administración General del Estado:

- **A1:** Cuerpo Superior de Sistemas y Tecnologías de la Información.
- **A2:** Gestión de Sistemas e Informática.
- **C1:** Técnicos Auxiliares de Informática.
- **C2:** Auxiliar Administrativo.

Funciona en el navegador, sin instalación, y guarda el progreso en ese mismo navegador.

## Qué incluye

- **Teoría:** 58 temas y 57 unidades de ampliación, repartidos según el programa de cada oposición.
- **Preguntas:** más de 11.000, entre oficiales del INAP y de práctica, con explicación en las de práctica.
- **Simulacros** con tiempo, repaso de errores y psicotécnicos.
- **Vídeos narrados**, que también se pueden escuchar en segundo plano.

## Cómo usarla

Se abre desde GitHub Pages. En local hay que servirla por HTTP, porque no funciona abriendo `index.html` con doble clic:

```bash
python3 -m http.server 8000
# y abre http://localhost:8000
```

## Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | La aplicación completa. |
| `questions.json` | Preguntas e índice del temario del A2. |
| `temario/*.json` | Teoría de los 58 temas. Es la versión vigente: se edita directamente. |
| `ampliacion.json` | Unidades de ampliación, preguntas añadidas y programas de A1, C1 y C2. |
| `videos/` | Vídeos y audios narrados. Los `n-*.mp4` son de las unidades de ampliación. |
| `fuentes/` | Textos y scripts con los que se generan `index.html` y `ampliacion.json`. Es una copia de referencia: los scripts esperan otra estructura de carpetas. |
| `build.py`, `data/`, `tools/` | Generador de la primera versión, solo del A2. |

**No ejecutes `build.py`:** sobrescribiría `questions.json` y `temario/` con textos antiguos, sin las correcciones posteriores.

## Aviso

Material de estudio personal. Las preguntas oficiales proceden de los exámenes publicados por el INAP. La teoría y las preguntas de práctica pueden contener errores o quedar desactualizadas cuando cambie la normativa: ante la duda, consulta el BOE y la convocatoria vigente.
