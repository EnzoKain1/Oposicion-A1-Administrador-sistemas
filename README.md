# Tests GSI A2 — oposición de Gestión de Sistemas e Informática del Estado

Aplicación web de estudio para la oposición al Cuerpo de Gestión de Sistemas e Informática de la Administración del Estado (GSI, subgrupo A2). Funciona en el navegador, sin servidor propio ni instalación, y guarda tu progreso en el propio navegador.

## Qué incluye

- **1.541 preguntas oficiales** de los exámenes del INAP, organizadas por tema en tests fijos de 30 preguntas (más el resto), y un test aleatorio con todas ellas.
- **2.880 preguntas de práctica**: 3 tests de 30 preguntas por cada uno de los 32 temas.
- **Teoría completa de los 58 temas** del programa (bloques I a IV), revisada frente a las preguntas oficiales. Las cifras y los plazos legales del Bloque I se han contrastado con el texto consolidado del BOE.
- Estadísticas de aciertos y fallos por tema, con repaso de las preguntas falladas.

## Cómo usarla

La app carga `questions.json` y los ficheros de `temario/` con `fetch`, así que necesita servirse por HTTP; no funciona abriendo `index.html` con doble clic.

```bash
python3 -m http.server 8000
# y abre http://localhost:8000
```

También se puede publicar con **GitHub Pages**: en *Settings → Pages*, elige *Deploy from a branch*, la rama `main` y la carpeta `/ (root)`.

El progreso se guarda en el `localStorage` del navegador (clave `gsi-a2-v1`), así que es propio de cada navegador y cada dispositivo.

## Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | La aplicación completa (HTML, CSS y JavaScript en un solo fichero). |
| `questions.json` | Temas, preguntas oficiales (`of: 1`) y de práctica, e índice del temario. Lo genera `build.py`. |
| `temario/*.json` | Teoría de cada uno de los 58 temas. La genera `build.py`. |
| `build.py` | Script que genera `questions.json` y `temario/` a partir de `data/`. |
| `data/oficial.json` | Preguntas oficiales del INAP, con las respuestas corregidas. |
| `data/gen/*.txt` | Preguntas de práctica, en formato `pregunta \|\| correcta \|\| mal1 \|\| mal2 \|\| mal3 \|\| explicación`, agrupadas bajo `# N` (número de tema). |
| `data/full/{tema}[a-z].txt` | Teoría en Markdown por tema y por partes. Las letras finales (`z`) son ampliaciones y profundizaciones. |
| `videos/` | Vídeos narrados del tema IV.1 (.mp4) y su audio (.mp3) para escucharlos en segundo plano desde la teoría. |
| `tools/` | Scripts con los que se generaron los vídeos narrados del tema IV.1 (guion, diapositivas y voz con Piper). |

## Regenerar las preguntas y la teoría

```bash
python3 build.py
```

Limitaciones del formato de la teoría que entiende `build.py`: encabezados `###` y `####`, listas de dos niveles como máximo (`- ` y `  - `) y sin tablas.

## Aviso

Material de estudio personal. Las preguntas oficiales proceden de los exámenes publicados por el INAP. La teoría y las preguntas de práctica pueden contener errores o quedar desactualizadas cuando cambie la normativa: ante la duda, consulta el BOE y la convocatoria vigente.
