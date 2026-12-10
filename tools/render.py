import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
import sys as _s; _s.path.insert(0,'/home/claude/video')
TOPIC = os.environ.get('TOPIC', 'IV.1')
if TOPIC != 'IV.1':
    _n = TOPIC.split('.')[1]; import importlib; DIAG = importlib.import_module('diag' + _n).DIAG; from diag import G
    exec(open(f'/home/claude/video/iv{_n}.py').read())
else:
    from diag import DIAG, G
    exec(open('/home/claude/video/full.py').read())
    TCODE='IV.1'; TL1='Administración del SO'; TL2='y del software de base'
PART = 1
S = PARTS[PART]
W, H = 1920, 1080
F = '/usr/share/fonts/truetype/google-fonts/ofl/firasans/'
def font(n, s): return ImageFont.truetype(F + n, s)
f_title = font('FiraSans-SemiBold.ttf', 62)
f_item = font('FiraSans-Regular.ttf', 40)
f_item_b = font('FiraSans-Medium.ttf', 40) if os.path.exists(F+'FiraSans-Medium.ttf') else font('FiraSans-SemiBold.ttf', 40)
f_sec = font('FiraSans-SemiBold.ttf', 34)
f_small = font('FiraSans-Regular.ttf', 26)
f_tag = font('FiraSans-Bold.ttf', 96)

BG = '#EEF2F4'; INK = '#12222E'; DIM = '#7D8C97'; RAIL = '#12222E'; AMBER = '#F2A541'; BLUE = '#1F6FD1'; CARD = '#FFFFFF'
RAIL_W = 420


def wrap(d, text, f, maxw):
    words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def frame(i, k):
    """escena i, con k puntos visibles (el k-ésimo resaltado)"""
    s = S[i]
    secs = []
    for q in S:
        if q['sec'] not in secs: secs.append(q['sec'])
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    # raíl izquierdo
    d.rectangle([0, 0, RAIL_W, H], fill=RAIL)
    d.text((56, 60), TCODE, font=f_tag, fill=AMBER)
    d.text((60, 180), TL1, font=f_small, fill='#B9C6CF')
    d.text((60, 214), TL2, font=f_small, fill='#B9C6CF')
    d.text((60, 248), f'Parte {PART} de 2', font=f_small, fill=AMBER)
    # índice de secciones
    y = 320
    cur = secs.index(s['sec'])
    lo = max(0, min(cur - 6, len(secs) - 13))
    for j in range(lo, min(len(secs), lo + 13)):
        name = secs[j]
        if j == cur:
            d.rectangle([40, y - 6, RAIL_W - 30, y + 38], fill='#1F3445')
            d.rectangle([40, y - 6, 46, y + 38], fill=AMBER)
            d.text((64, y), name, font=f_small, fill='#FFFFFF')
        else:
            d.text((64, y), name, font=f_small, fill='#6F8291' if j < cur else '#9FB0BC')
        y += 46
    # progreso
    prog = (i + 1) / len(S)
    d.rectangle([60, H - 70, RAIL_W - 60, H - 64], fill='#2A4052')
    d.rectangle([60, H - 70, 60 + (RAIL_W - 120) * prog, H - 64], fill=AMBER)
    d.text((60, H - 56), f'{i+1} / {len(S)}', font=f_small, fill='#9FB0BC')
    # título
    x0 = RAIL_W + 90; maxw = W - x0 - 100
    d.text((x0, 86), s['sec'].upper() if False else s['sec'], font=f_sec, fill=BLUE)
    ty = 140
    for ln in wrap(d, s['title'], f_title, maxw):
        d.text((x0, ty), ln, font=f_title, fill=INK); ty += 74
    ty += 30
    if s['title'] in DIAG:
        top = ty - 10; bottom = H - 175
        aw, ah = 1320, 640
        sc = min(1.0, (bottom - top) / ah, (W - x0 - 60) / aw)
        layer = Image.new('RGBA', (aw, ah), (0, 0, 0, 0))
        DIAG[s['title']](G(layer, 0, 0, aw, ah, k))
        if sc < 1: layer = layer.resize((int(aw * sc), int(ah * sc)), Image.LANCZOS)
        ox = x0 - 20 + ((W - x0 - 60) - layer.width) // 2
        im.paste(layer, (ox, top), layer)
        d = ImageDraw.Draw(im)
        if k > 0:
            txt = s['items'][k - 1][0]
            cy0 = H - 150
            d.rounded_rectangle([x0 - 24, cy0, W - 90, H - 40], radius=16, fill=CARD)
            d.rectangle([x0 - 24, cy0, x0 - 14, H - 40], fill=AMBER)
            fz = f_item_b
            lines = wrap(d, txt, fz, W - 90 - x0 - 40)
            if len(lines) > 2:
                fz = font('FiraSans-Medium.ttf', 32) if os.path.exists(F+'FiraSans-Medium.ttf') else font('FiraSans-SemiBold.ttf', 32)
                lines = wrap(d, txt, fz, W - 90 - x0 - 40)
            lh = fz.size + 10; yy = cy0 + (H - 40 - cy0) / 2 - len(lines) * lh / 2
            for ln in lines:
                d.text((x0 + 10, yy), ln, font=fz, fill=INK); yy += lh
        return im
    # puntos
    for j in range(k):
        txt = s['items'][j][0]
        active = (j == k - 1)
        lines = wrap(d, txt, f_item_b if active else f_item, maxw - 70)
        hgt = len(lines) * 52 + 34
        if active:
            d.rounded_rectangle([x0 - 24, ty - 14, W - 90, ty + hgt - 20], radius=14, fill=CARD)
            d.rectangle([x0 - 24, ty - 14, x0 - 16, ty + hgt - 20], fill=AMBER)
        d.ellipse([x0 + 6, ty + 18, x0 + 20, ty + 32], fill=AMBER if active else '#B5C2CB')
        ly = ty
        for ln in lines:
            d.text((x0 + 46, ly), ln, font=f_item_b if active else f_item, fill=INK if active else '#4E5E6A')
            ly += 52
        ty += hgt + 10
    return im

if __name__ == '__main__':
    os.makedirs('png', exist_ok=True)
    for a in sys.argv[1:]:
        i, k = map(int, a.split(','))
        frame(i, k).save(f'png/test_{i}_{k}.png')
