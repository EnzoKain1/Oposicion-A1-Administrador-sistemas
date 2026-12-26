o=open('index.orig.html',encoding='utf8').read()
def cut(a,b,inc=False):
    i=o.index(a); j=o.index(b,i+1); return o[i:j]
vid=cut("const GHP=","function renderTeoria(){")
imp=cut("function renderImport(){","function start(kind,el){")
# renderPreview/parse incluidos en ese tramo
ev=cut(" else if(id==='doimp')","document.addEventListener('keydown'")
imp=imp.replace("<p class=\"note\">La app ya trae","<h2 style=\"margin-top:0\">Importar exámenes del A2</h2><p class=\"note\">La app ya trae",1)
# "norm" se define dentro del tramo importado
media=o[o.rindex("<script>"):o.rindex("</script>")+9]
nav=dict(__import__('re').findall(r'<button data-v="(\w+)"[^>]*>(<svg.*?</svg>)',o))
player=cut('<div id="rp"','<script>').replace('class="side"','class="sideb"')
js=open('app.js',encoding='utf8').read().replace('/*VIDEOS*/',vid).replace('/*PSICO*/',open('psico.js',encoding='utf8').read()).replace('/*IMPORTAR*/',imp).replace('/*IMPEV*/',ev)
psi='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="6" r="3"/><path d="M15 3h6v6h-6zM6 14l3.5 6h-7z"/><circle cx="18" cy="18" r="3"/></svg>'
clk='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9 2h6"/></svg>'
html=f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121417" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Oposiciones">
<title>Oposiciones A1, A2, C1 y C2</title>
<meta name="claude:search" content="App de estudio en español para cuatro oposiciones de la Administración del Estado: Cuerpo Superior TIC (A1), Gestión de Sistemas e Informática (A2), Técnicos Auxiliares de Informática (C1) y Auxiliar Administrativo (C2). Tiene temario por temas, vídeos narrados, tests con explicación, repaso de errores, psicotécnicos y simulacros con tiempo. Se parece a una hoja de respuestas de lectura óptica.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,400..800&display=swap" rel="stylesheet">
<style>
{open('app.css',encoding='utf8').read()}</style>
</head>
<body data-op="a2">
<a class="skip" href="#app">Ir al contenido</a>
<div class="shell">
<header class="side">
<h1>Oposiciones del Estado</h1>
<div class="ops" role="group" aria-label="Oposición">
<button data-op="a1" aria-pressed="false"><b>A1</b><span>Superior TIC</span></button>
<button data-op="a2" aria-pressed="true"><b>A2</b><span>Gestión GSI</span></button>
<button data-op="c1" aria-pressed="false"><b>C1</b><span>Técnico TAI</span></button>
<button data-op="c2" aria-pressed="false"><b>C2</b><span>Auxiliar</span></button>
</div>
<nav id="nav" aria-label="Secciones">
<button data-v="teoria" aria-current="page">{nav['teoria']}Temario</button>
<button data-v="temas">{nav['temas']}Tests</button>
<button data-v="psico" data-only="c2" hidden>{psi}Psicotécnicos</button>
<button data-v="errores">{nav['errores']}Errores<span class="badge" id="nerr" hidden></span></button>
<button data-v="simulacro">{clk}Simulacro</button>
<button data-v="importar" data-only="a2">{nav['importar']}Importar</button>
</nav>
</header>
<main id="app" tabindex="-1" style="outline:0"><p class="note">Cargando el temario…</p></main>
</div>
{player}<script>
{{
{js}}}
</script>
{media}
</body>
</html>
'''
assert "au.src='videos/'+f+'.mp3'" in html
html=html.replace("au.src='videos/'+f+'.mp3'","au.src=(window.opoMedia||{})[f]||'videos/'+f+'.mp3'")
html=html.replace("artist:'Tests GSI A2'","artist:'Oposiciones A1, A2, C1 y C2'").replace("alias","alias")
open('site/index.html','w',encoding='utf8').write(html)
import re
open('chk.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',html,flags=re.S)))
