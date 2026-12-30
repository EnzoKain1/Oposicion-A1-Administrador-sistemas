# Oposiciones de informática del Estado: A1, A2, C1 y C2

Aplicación web de estudio para cuatro oposiciones de la Administración General del Estado:

- **A1:** Cuerpo Superior de Sistemas y Tecnologías de la Información.
- **A2:** Gestión de Sistemas e Informática.
- **C1:** Técnicos Auxiliares de Informática.
- **C2:** Auxiliar Administrativo.

Funciona en el navegador, sin instalación, y guarda el progreso en ese mismo navegador.

## Qué incluye

- **Teoría:** 58 temas y 57 unidades de ampliación, repartidos según el programa de cada oposición.
- **Preguntas:** más de 14.000, entre oficiales y de práctica.
- **Exámenes oficiales:** 49 exámenes completos o por partes: 14 del A2 (2008-2025; a varios les faltan preguntas), 11 del C1 (2018-2025), 11 del C2 (2017-2026) y 13 del A1 (2013-2022). Las del A2 llevan explicación; la mayoría de las demás solo da la respuesta oficial.
- **Simulacros** con tiempo, repaso de errores y psicotécnicos.
- **Copia de seguridad** del progreso, al final de la pantalla Temario, para guardarlo o pasarlo a otro dispositivo.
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
| `oficiales.json`, `img/` | Exámenes oficiales de C1, C2 y A1, con sus tablas y diagramas. |
| `privacidad.html`, `condiciones.html`, `404.html`, `paginas.css` | Páginas sueltas y su estilo. |
| `fonts/`, `iconos/`, `vendor/` | Tipografía Archivo (OFL), iconos y pdf.js (Apache 2.0), servidos desde aquí para no depender de terceros. |
| `fuentes/` | Textos y scripts con los que se generan `index.html` y `ampliacion.json`. Es una copia de referencia: los scripts esperan otra estructura de carpetas. |
| `build.py`, `data/`, `tools/` | Generador de la primera versión, solo del A2. |

**No ejecutes `build.py`:** sobrescribiría `questions.json` y `temario/` con textos antiguos, sin las correcciones posteriores.

## Aviso

Material de estudio personal. Las preguntas oficiales proceden de los exámenes publicados por el INAP. Las del C1 y el C2 se tomaron de copias públicas en GitHub (z115666/simulador-tai, Rudedev1/Examenes-GSI-TAI y S16LEPNIR/oposita) y las del A1, de la recopilación de Preparatic, que a veces retoca enunciados o respuestas; solo se usan las preguntas y las respuestas. La teoría y las preguntas de práctica pueden contener errores o quedar desactualizadas cuando cambie la normativa: ante la duda, consulta el BOE y la convocatoria vigente.
