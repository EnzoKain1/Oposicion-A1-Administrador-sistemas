# Esquemas dibujados para las escenas. Cada función recibe un lienzo G (área 1320x640) y dibuja
# los elementos del grupo g cuando k >= g; el grupo k (si k>0) se resalta.
from PIL import ImageFont, ImageDraw
import math
F = '/usr/share/fonts/truetype/google-fonts/ofl/firasans/'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
_fc = {}
def fnt(size, w='r'):
    key = (size, w)
    if key not in _fc:
        path = {'r': F + 'FiraSans-Regular.ttf', 'b': F + 'FiraSans-SemiBold.ttf', 'x': F + 'FiraSans-Bold.ttf', 'm': MONO}[w]
        _fc[key] = ImageFont.truetype(path, size)
    return _fc[key]

INK = '#12222E'; MUTE = '#5E6E7A'; LINE = '#C5D0D8'; CARD = '#FFFFFF'; AMBER = '#F2A541'
BLUE = '#1F6FD1'; BLUEL = '#DCE9FA'; GREEN = '#23885A'; GREENL = '#DDF1E6'; RED = '#C8463D'; REDL = '#F8E1DE'
AMBL = '#FDEBC8'; GREY = '#E3E9ED'; NAVY = '#12222E'

class G:
    def __init__(s, im, x, y, w, h, k):
        s.d = ImageDraw.Draw(im); s.x = x; s.y = y; s.w = w; s.h = h; s.k = k
    def v(s, g): return g <= s.k
    def c(s, g): return g > 0 and g == s.k
    def P(s, x, y): return (s.x + x, s.y + y)
    def wrap(s, t, f, mw):
        out = []
        for para in t.split('\n'):
            cur = ''
            for wd in para.split(' '):
                tt = (cur + ' ' + wd).strip()
                if s.d.textlength(tt, font=f) <= mw or not cur: cur = tt
                else: out.append(cur); cur = wd
            out.append(cur)
        return out
    def text(s, x, y, t, g=0, size=28, w='r', fill=INK, anchor='mm', mw=None):
        if not s.v(g): return
        f = fnt(size, w)
        lines = s.wrap(t, f, mw) if mw else t.split('\n')
        lh = int(size * 1.22); y0 = y - (len(lines) - 1) * lh / 2 if anchor[1] == 'm' else y
        for i, ln in enumerate(lines):
            s.d.text(s.P(x, y0 + i * lh), ln, font=f, fill=fill, anchor=anchor)
    def box(s, x, y, w, h, t='', g=0, fill=CARD, fg=INK, size=28, wt='b', r=14, sub=None, subsize=22, edge=None, mono=False):
        if not s.v(g): return
        cur = s.c(g)
        X, Y = s.P(x, y)
        if cur:
            s.d.rounded_rectangle([X - 7, Y - 7, X + w + 7, Y + h + 7], radius=r + 6, fill=AMBL)
        s.d.rounded_rectangle([X, Y, X + w, Y + h], radius=r, fill=fill,
                              outline=AMBER if cur else (edge or LINE), width=5 if cur else 2)
        if t:
            f = fnt(size, 'm' if mono else wt)
            lines = s.wrap(t, f, w - 24)
            lh = int(size * 1.2); tot = len(lines) * lh + ((subsize * 1.25 * len(s.wrap(sub, fnt(subsize), w - 24))) + 4 if sub else 0)
            cy = Y + h / 2 - tot / 2 + lh / 2
            for i, ln in enumerate(lines):
                s.d.text((X + w / 2, cy + i * lh), ln, font=f, fill=fg, anchor='mm')
            if sub:
                fs = fnt(subsize); sl = s.wrap(sub, fs, w - 24)
                sy = cy + len(lines) * lh - lh / 2 + 6
                for j, ln in enumerate(sl):
                    s.d.text((X + w / 2, sy + j * subsize * 1.25), ln, font=fs, fill=MUTE if fg == INK else fg, anchor='ma')
    def arrow(s, x1, y1, x2, y2, g=0, fill=MUTE, w=4, head=16, label=None, lsize=22, both=False, dash=False):
        if not s.v(g): return
        if s.c(g): fill = AMBER; w = w + 2
        A = s.P(x1, y1); B = s.P(x2, y2)
        ang = math.atan2(B[1] - A[1], B[0] - A[0])
        def hd(P, a):
            p1 = (P[0] - head * math.cos(a - 0.45), P[1] - head * math.sin(a - 0.45))
            p2 = (P[0] - head * math.cos(a + 0.45), P[1] - head * math.sin(a + 0.45))
            s.d.polygon([P, p1, p2], fill=fill)
        end = (B[0] - head * 0.7 * math.cos(ang), B[1] - head * 0.7 * math.sin(ang))
        st = A
        if both: st = (A[0] + head * 0.7 * math.cos(ang), A[1] + head * 0.7 * math.sin(ang))
        if dash:
            L = math.dist(st, end); n = max(1, int(L // 18))
            for i in range(0, n, 2):
                a = (st[0] + (end[0] - st[0]) * i / n, st[1] + (end[1] - st[1]) * i / n)
                b = (st[0] + (end[0] - st[0]) * min(i + 1, n) / n, st[1] + (end[1] - st[1]) * min(i + 1, n) / n)
                s.d.line([a, b], fill=fill, width=w)
        else:
            s.d.line([st, end], fill=fill, width=w)
        hd(B, ang)
        if both: hd(A, ang + math.pi)
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            s.text(mx, my - 18, label, g, lsize, 'b', AMBER if s.c(g) else MUTE)
    def line(s, pts, g=0, fill=LINE, w=3):
        if not s.v(g): return
        s.d.line([s.P(*p) for p in pts], fill=AMBER if s.c(g) else fill, width=w + (2 if s.c(g) else 0))
    def circle(s, x, y, r, t='', g=0, fill=CARD, fg=INK, size=26, wt='b', edge=None):
        if not s.v(g): return
        cur = s.c(g); X, Y = s.P(x, y)
        if cur: s.d.ellipse([X - r - 7, Y - r - 7, X + r + 7, Y + r + 7], fill=AMBL)
        s.d.ellipse([X - r, Y - r, X + r, Y + r], fill=fill, outline=AMBER if cur else (edge or LINE), width=5 if cur else 2)
        if t: s.text(x, y, t, g, size, wt, fg)
    def rect(s, x, y, w, h, g=0, fill=GREY, r=0):
        if not s.v(g): return
        X, Y = s.P(x, y); s.d.rounded_rectangle([X, Y, X + w, Y + h], radius=r, fill=fill)

# ---------------------------------------------------------------- PARTE 1
def d_software_base(G):
    layers = [("Aplicaciones de usuario", 0, GREY, INK), ("Middleware · SGBD · hipervisores · contenedores", 4, BLUEL, INK),
              ("Entornos de ejecución: JVM · CLR", 3, BLUEL, INK), ("Traductores: compiladores, intérpretes, enlazadores", 2, BLUEL, INK),
              ("Sistema operativo + controladores (drivers)", 1, NAVY, '#FFFFFF'), ("Firmware: BIOS / UEFI", 1, NAVY, '#FFFFFF'),
              ("Hardware", 0, GREY, INK)]
    for i, (t, g, f, fg) in enumerate(layers):
        G.box(260, 12 + i * 88, 800, 74, t, g, fill=f, fg=fg, size=28)
    G.text(130, 300, "Software\nde base", 0, 30, 'b', BLUE)
    G.line([(205, 100), (230, 100), (230, 540), (205, 540)], 0, BLUE, 3)

def d_dos_visiones(G):
    G.box(60, 40, 560, 110, "Programas", 0, GREY, size=32)
    G.box(60, 470, 560, 110, "Hardware", 0, GREY, size=32)
    G.box(60, 255, 560, 110, "Sistema operativo", 0, NAVY, '#FFFFFF', size=34)
    G.arrow(250, 170, 250, 245, 1, label=None)
    G.text(340, 205, "abstracciones", 1, 24, 'b', MUTE, 'lm')
    G.arrow(430, 455, 430, 375, 2)
    G.text(250, 420, "reparte", 2, 24, 'b', MUTE, 'mm')
    G.box(700, 40, 580, 260, "Máquina extendida (descendente)", 1, BLUEL, sub="Ficheros en vez de sectores · procesos en vez de instrucciones", size=30, subsize=26)
    G.box(700, 330, 580, 250, "Gestor de recursos (ascendente)", 2, GREENL, sub="CPU: en el tiempo · memoria y disco: en el espacio", size=30, subsize=26)
    G.text(960, 615, "Comodidad · eficiencia · evolución · seguridad", 3, 24, 'b', BLUE)

def d_anillos(G):
    cx, cy = 400, 320
    for r, t, f, g in [(300, "Anillo 3 · modo usuario", GREENL, 2), (220, "Anillos 1-2", GREY, 1), (140, "Anillo 0", AMBL, 1)]:
        G.circle(cx, cy, r, '', g, f)
    G.text(cx, cy, "Núcleo\n(kernel)", 1, 32, 'x')
    G.text(cx, cy - 180, "drivers (casi sin uso)", 1, 22, 'r', MUTE)
    G.text(cx, cy - 262, "Aplicaciones", 2, 28, 'b', GREEN)
    G.box(800, 60, 470, 100, "Aplicación", 3, GREENL, size=32)
    G.box(800, 450, 470, 110, "Núcleo", 3, NAVY, '#FFFFFF', size=32)
    G.arrow(1035, 170, 1035, 440, 3)
    G.text(1050, 270, "llamada al sistema", 3, 24, 'b', INK, 'lm')
    G.text(800, 395, "open · read · write · fork · exec", 3, 20, 'm', MUTE, 'lm')
    G.text(1050, 315, "trap → modo núcleo", 3, 22, 'r', MUTE, 'lm')

def d_nucleos(G):
    cols = [("Monolítico", 1, "Linux (modular)"), ("Micronúcleo", 2, "Mach · MINIX 3 · QNX"), ("Híbrido", 3, "Windows NT · XNU")]
    for i, (n, g, ex) in enumerate(cols):
        x = 20 + i * 435
        G.text(x + 195, 20, n, g, 34, 'x')
        G.rect(x, 60, 390, 230, g, '#EEF6EF', 12); G.text(x + 195, 82, "modo usuario", g, 22, 'b', GREEN)
        G.rect(x, 300, 390, 260, g, '#F3F0FA', 12); G.text(x + 195, 322, "modo núcleo", g, 22, 'b', '#6B4FA3')
        G.text(x + 195, 605, ex, g, 26, 'b', BLUE)
    # monolítico
    G.box(40, 110, 350, 70, "Aplicaciones", 1, CARD, size=26)
    G.box(40, 350, 350, 190, "Todo en el núcleo:", 1, NAVY, '#FFFFFF', size=26, sub="procesos · memoria · ficheros · red · drivers", subsize=22)
    # micro
    G.box(475, 110, 350, 60, "Aplicaciones", 2, CARD, size=24)
    for j, t in enumerate(["Ficheros", "Red", "Drivers"]):
        G.box(475 + j * 118, 190, 108, 80, t, 2, BLUEL, size=21)
    G.box(540, 420, 220, 110, "Mínimo:", 2, NAVY, '#FFFFFF', size=24, sub="IPC · memoria · procesos", subsize=20)
    # híbrido
    G.box(910, 110, 350, 70, "Aplicaciones", 3, CARD, size=26)
    G.box(910, 350, 350, 80, "Servicios en núcleo", 3, BLUEL, size=24)
    G.box(980, 450, 210, 90, "Micro-\nnúcleo", 3, NAVY, '#FFFFFF', size=24)

def d_estados(G):
    pos = {'Nuevo': (110, 120), 'Listo': (430, 120), 'Ejecución': (850, 120), 'Terminado': (1180, 120), 'Bloqueado': (640, 430)}
    gg = {'Nuevo': 3, 'Listo': 3, 'Ejecución': 3, 'Terminado': 3, 'Bloqueado': 3}
    for n, (x, y) in pos.items():
        G.circle(x, y, 92, n, 0 if False else 3, BLUEL if n == 'Ejecución' else CARD, size=25)
    G.arrow(205, 120, 335, 120, 3, label="admitir")
    G.arrow(525, 100, 755, 100, 3, label="planificador")
    G.arrow(755, 150, 525, 150, 3)
    G.text(640, 180, "expropiación", 3, 22, 'b', MUTE)
    G.arrow(945, 120, 1085, 120, 3, label="exit")
    G.arrow(820, 205, 700, 355, 3, label="espera E/S")
    G.arrow(570, 360, 460, 205, 3, label="")
    G.text(430, 300, "fin E/S", 3, 22, 'b', MUTE)
    G.box(30, 320, 370, 170, "Proceso", 1, CARD, size=28, sub="BCP: PID · contador de programa · registros · prioridad", subsize=21)
    G.box(30, 505, 370, 110, "Hilo", 2, BLUEL, size=28, sub="comparte la memoria del proceso", subsize=21)
    G.box(900, 400, 380, 140, "Zombi", 4, REDL, size=30, sub="terminado; el padre no ha recogido su estado", subsize=21)
    G.arrow(1180, 215, 1130, 395, 4, dash=True)

def d_planif(G):
    G.text(20, 30, "Round Robin · cuanto = 2", 3, 30, 'x', INK, 'lm')
    seq = [('P1', BLUEL), ('P2', GREENL), ('P3', AMBL), ('P1', BLUEL), ('P2', GREENL), ('P1', BLUEL)]
    for i, (p, f) in enumerate(seq):
        G.box(20 + i * 205, 70, 200, 90, p, 3, f, size=30, r=6)
        G.text(20 + i * 205, 185, str(i * 2), 3, 22, 'r', MUTE)
    G.text(20 + 6 * 205, 185, "12", 3, 22, 'r', MUTE)
    G.box(20, 250, 400, 150, "FCFS", 1, CARD, size=30, sub="orden de llegada", subsize=24)
    G.box(450, 250, 400, 150, "SJF / SRTF", 1, CARD, size=30, sub="el más corto primero: mínima espera media", subsize=22)
    G.box(880, 250, 400, 150, "Prioridades", 2, CARD, size=30, sub="inanición → envejecimiento", subsize=24)
    G.box(20, 450, 620, 150, "Linux", 4, NAVY, '#FFFFFF', size=30, sub="CFS (2007) → EEVDF (núcleo 6.6, 2023)", subsize=24)
    G.box(660, 450, 620, 150, "Windows", 4, BLUEL, size=30, sub="prioridades expropiativas, 32 niveles", subsize=24)

def d_interbloqueo(G):
    G.circle(250, 160, 95, "P1", 0, BLUEL, size=34); G.circle(250, 480, 95, "P2", 0, BLUEL, size=34)
    G.box(560, 110, 170, 100, "R1", 0, GREY, size=34, r=8); G.box(560, 430, 170, 100, "R2", 0, GREY, size=34, r=8)
    G.arrow(350, 160, 550, 160, 3, label="espera")
    G.arrow(645, 220, 340, 420, 3, label="")
    G.text(520, 300, "asignado", 3, 22, 'b', MUTE)
    G.arrow(350, 480, 550, 480, 3, label="espera")
    G.arrow(645, 420, 340, 220, 3)
    G.text(470, 375, "asignado", 3, 22, 'b', MUTE)
    G.text(1030, 40, "Condiciones de Coffman", 3, 30, 'x')
    for i, t in enumerate(["Exclusión mutua", "Retención y espera", "No expropiación", "Espera circular"]):
        G.box(820, 80 + i * 105, 420, 88, t, 3, AMBL if i == 3 else CARD, size=27)
    G.box(820, 515, 420, 100, "Banquero (evitar)", 4, GREENL, size=27, sub="prevención · evitación · detección", subsize=20)

def d_memoria(G):
    G.text(130, 20, "Memoria virtual", 2, 28, 'x')
    for i in range(5):
        G.box(40, 60 + i * 95, 180, 80, f"Página {i}", 2, BLUEL, size=24, r=6)
    G.box(380, 190, 230, 210, "MMU", 3, NAVY, '#FFFFFF', size=36, sub="+ TLB", subsize=28)
    G.arrow(230, 300, 370, 300, 3)
    G.text(1060, 20, "Memoria física (marcos de 4 KB)", 2, 28, 'x')
    for i in range(4):
        G.box(780, 60 + i * 95, 180, 80, f"Marco {i}", 2, GREY, size=24, r=6)
    G.arrow(620, 270, 770, 140, 3); G.arrow(620, 330, 770, 330, 3)
    G.box(1030, 200, 250, 210, "Disco: swap", 1, AMBL, size=30, sub="pagefile.sys", subsize=24)
    G.arrow(970, 300, 1020, 300, 1, label="", both=True)
    G.text(1155, 440, "fallo de página", 3, 24, 'b', RED)
    G.box(40, 560 - 20, 1240, 90, "Reemplazo: óptimo · FIFO (anomalía de Belady) · LRU · reloj  →  thrashing si se pagina sin parar", 4, CARD, size=25)

def d_unix(G):
    G.box(470, 10, 360, 100, "UNIX · Bell Labs 1969", 1, NAVY, '#FFFFFF', size=28, sub="Thompson y Ritchie · en C en 1973", subsize=20)
    G.box(80, 220, 420, 90, "System V (AT&T)", 3, BLUEL, size=30)
    G.box(800, 220, 420, 90, "BSD (Berkeley)", 3, GREENL, size=30)
    G.arrow(560, 115, 300, 210, 3); G.arrow(740, 115, 1000, 210, 3)
    for i, t in enumerate(["AIX (IBM)", "HP-UX", "Solaris (Oracle)"]):
        G.box(20 + i * 180, 380, 170, 80, t, 3, CARD, size=22)
    for i, t in enumerate(["FreeBSD", "OpenBSD", "NetBSD", "macOS"]):
        G.box(700 + i * 150, 380, 140, 80, t, 3, CARD, size=22)
    G.box(20, 520, 600, 100, "POSIX = IEEE 1003", 4, AMBL, size=30, sub="Single UNIX Specification · The Open Group", subsize=22)
    G.box(700, 520, 580, 100, "Linux: inspirado en Unix (no deriva)", 2, CARD, size=26, sub="filosofía: herramientas pequeñas + tuberías", subsize=21)

def d_distros(G):
    fams = [("Red Hat", 60, [("RHEL", 1), ("Fedora", 1), ("CentOS Stream", 1), ("Rocky · Alma · Oracle", 2)], BLUEL),
            ("Debian", 490, [("Debian", 3), ("Ubuntu (LTS 2 años)", 3), ("Linux Mint", 3)], GREENL),
            ("SUSE y otras", 920, [("SLES · openSUSE", 4), ("Arch", 4), ("Alpine", 4), ("Gentoo", 4)], AMBL)]
    for n, x, items, f in fams:
        g0 = items[0][1]
        G.box(x, 10, 340, 90, n, g0, NAVY, '#FFFFFF', size=32)
        for j, (t, g) in enumerate(items):
            G.line([(x + 25, 100), (x + 25, 182 + j * 105), (x + 50, 182 + j * 105)], g, LINE, 3)
        for j, (t, g) in enumerate(items):
            G.box(x + 50, 140 + j * 105, 290, 84, t, g, f, size=25)
    G.text(1100, 600, "+ LliureX · Guadalinex", 5, 26, 'b', BLUE)
    G.text(400, 600, ".rpm  ·  dnf", 1, 26, 'm', MUTE); G.text(830, 600, ".deb  ·  apt", 3, 26, 'm', MUTE)

def d_windows(G):
    pts = [("1993", "NT 3.1", 1), ("2001", "XP", 1), ("2015", "Windows 10", 2), ("2021", "Windows 11", 3)]
    G.line([(40, 160), (1280, 160)], 0, LINE, 4)
    for i, (y, n, g) in enumerate(pts):
        x = 120 + i * 340
        G.circle(x, 160, 22, '', g, NAVY)
        G.text(x, 100, y, g, 28, 'x'); G.text(x, 215, n, g, 28, 'b', BLUE)
    G.box(870, 250, 420, 110, "Fin de soporte de W10", 2, REDL, size=27, sub="14/10/2025 (ESU de pago)", subsize=22)
    G.box(40, 250, 560, 110, "W11 exige TPM 2.0 y Secure Boot", 3, AMBL, size=27)
    for i, (n, g) in enumerate([("Server 2016", 4), ("2019", 4), ("2022", 4), ("2025", 4)]):
        G.box(40 + i * 210, 420, 195, 80, n, g, BLUEL, size=26)
    G.box(900, 400, 390, 120, "5 años estándar\n+ 5 ampliados", 4, CARD, size=26)
    G.box(40, 540, 1250, 80, "Standard · Datacenter (VM ilimitadas) · Server Core (sin GUI: menos ataque, menos parches)", 5, GREENL, size=25)

def d_mbr_gpt(G):
    G.text(320, 20, "BIOS + MBR", 1, 34, 'x')
    G.box(20, 70, 110, 120, "MBR", 1, NAVY, '#FFFFFF', size=24, r=4)
    for i in range(4):
        G.box(140 + i * 125, 70, 115, 120, f"P{i+1}", 1, BLUEL, size=26, r=4)
    G.text(320, 230, "4 primarias (o 3 + extendida) · ≤ 2 TiB", 1, 25, 'b', MUTE)
    G.text(980, 20, "UEFI + GPT", 2, 34, 'x')
    G.box(690, 70, 110, 120, "GPT", 2, NAVY, '#FFFFFF', size=24, r=4)
    G.box(810, 70, 130, 120, "ESP\nFAT32", 3, AMBL, size=22, r=4)
    for i in range(3):
        G.box(950 + i * 100, 70, 90, 120, f"P{i+2}", 2, GREENL, size=24, r=4)
    G.box(1250, 70, 40, 120, "", 2, NAVY, r=4)
    G.text(990, 230, "hasta 128 particiones · > 2 TiB · copia al final", 2, 25, 'b', MUTE)
    G.box(250, 330, 800, 120, "Secure Boot", 4, GREENL, size=34, sub="solo arranca cargadores y núcleos firmados → frena bootkits", subsize=24)
    G.text(650, 520, "POST → firmware → cargador → núcleo → init", 0, 28, 'b', BLUE)

def d_boot(G):
    steps = [("1", "Firmware", "POST · UEFI/BIOS", 0), ("2", "Cargador", "GRUB 2 · bootmgr + BCD", 1),
             ("3", "Núcleo", "drivers · initramfs · monta /", 2), ("4", "init (PID 1)", "systemd", 3)]
    for i, (n, t, sub, g) in enumerate(steps):
        x = 10 + i * 330
        G.circle(x + 145, 90, 46, n, g, NAVY, '#FFFFFF', size=34)
        G.box(x, 160, 290, 200, t, g, BLUEL if g < 3 else AMBL, size=32, sub=sub, subsize=23)
        if i < 3: G.arrow(x + 295, 260, x + 325, 260, g + 1)
    G.box(10, 430, 1280, 160, "Windows: winload → ntoskrnl → smss.exe → wininit → services.exe / lsass → winlogon", 4, GREY, size=27)

def d_targets(G):
    rows = [("0", "poweroff.target"), ("1", "rescue.target"), ("3", "multi-user.target"), ("5", "graphical.target"), ("6", "reboot.target")]
    G.text(200, 20, "Nivel SysV", 2, 28, 'x'); G.text(650, 20, "Target de systemd", 2, 28, 'x')
    for i, (n, t) in enumerate(rows):
        y = 60 + i * 92
        G.circle(200, y + 38, 36, n, 2, AMBL if n in "35" else CARD, size=30)
        G.arrow(250, y + 38, 380, y + 38, 2)
        G.box(390, y, 520, 76, t, 2, BLUEL if n in "35" else CARD, size=27, mono=True)
    G.box(960, 60, 330, 220, "systemctl", 3, NAVY, '#FFFFFF', size=30, sub="start · stop · restart · status · enable · disable", subsize=22)
    G.box(960, 320, 330, 210, "journalctl", 4, GREENL, size=30, sub="-u servicio · -f · -b", subsize=24)

def d_passwd(G):
    parts = [("ana", "usuario", 1), ("x", "en shadow", 2), ("1000", "UID", 1), ("1000", "GID", 1), ("Ana López", "comentario", 4), ("/home/ana", "directorio", 4), ("/bin/bash", "shell", 4)]
    x = 20
    G.text(640, 25, "/etc/passwd  (legible por todos)", 0, 30, 'x')
    f = fnt(30, 'm')
    for i, (t, lab, g) in enumerate(parts):
        w = G.d.textlength(t, font=f) + 30
        G.box(x, 80, w, 76, t, g, BLUEL, size=30, mono=True, r=6)
        G.text(x + w / 2, 190 + (i % 2) * 34, lab, g, 21, 'b', MUTE)
        x += w
        if i < len(parts) - 1:
            G.text(x + 9, 118, ":", 0, 34, 'x'); x += 18
    G.box(20, 270, 600, 160, "UID 0 = root", 1, AMBL, size=34, sub="sistema < 1000 · personas ≥ 1000", subsize=24)
    G.box(660, 270, 620, 160, "/etc/shadow", 3, NAVY, '#FFFFFF', size=34, sub="hash con sal (SHA-512, yescrypt) · solo root", subsize=24)
    G.box(20, 470, 1260, 110, "/etc/group · /etc/login.defs · /etc/skel (plantilla del home)", 4, CARD, size=27)

def d_rwx(G):
    G.text(640, 20, "Octal: cada permiso suma", 0, 30, 'x')
    vals = [("r", "4", "lectura"), ("w", "2", "escritura"), ("x", "1", "ejecución")]
    for i, (l, n, t) in enumerate(vals):
        x = 250 + i * 290
        G.box(x, 70, 230, 140, l, 1, BLUEL, size=56, wt='x', mono=True)
        G.text(x + 115, 240, f"= {n}   {t}", 1, 26, 'b')
    for i, (who, bits, val, f) in enumerate([("usuario", "rwx", "7", AMBL), ("grupo", "r-x", "5", GREENL), ("otros", "r-x", "5", GREENL)]):
        x = 150 + i * 340
        G.box(x, 310, 300, 120, bits, 3, f, size=44, mono=True, sub=who, subsize=24)
        G.text(x + 150, 470, val, 3, 54, 'x', BLUE)
    G.text(640, 560, "chmod 755 · umask 022 → ficheros 644, directorios 755", 5, 28, 'b', INK)
    G.text(640, 610, "en un directorio, x = poder entrar", 2, 24, 'b', MUTE)

def d_lsl(G):
    chars = list("-rwxr-x---")
    cols = [AMBL] + [BLUEL] * 3 + [GREENL] * 3 + [GREY] * 3
    for i, ch in enumerate(chars):
        G.box(140 + i * 104, 110, 94, 110, ch, 1 if i else 2, cols[i], size=54, mono=True, r=6)
    G.text(140 + 47, 260, "tipo", 2, 24, 'b')
    G.text(140 + 104 * 2 + 47, 260, "propietario", 1, 24, 'b')
    G.text(140 + 104 * 5 + 47, 260, "grupo", 1, 24, 'b')
    G.text(140 + 104 * 8 + 47, 260, "otros", 1, 24, 'b')
    G.box(40, 330, 600, 260, "Tipo de fichero", 2, CARD, size=28, sub="-  fichero   d  directorio   l  enlace\nc  carácter   b  bloque   p  tubería   s  socket", subsize=24)
    G.box(680, 330, 600, 120, "chmod u+x · g-w · o=r · a+r · -R", 3, AMBL, size=27, mono=False)
    G.box(680, 470, 600, 120, "chmod 640 = rw-r-----", 4, BLUEL, size=30, mono=True)

def d_especiales(G):
    G.text(640, 20, "El 4.º dígito, a la izquierda: chmod 4755", 0, 30, 'x')
    for i, (n, t, ex, f, g) in enumerate([("4000", "SUID", "se ejecuta como el dueño\n-rwsr-xr-x  /usr/bin/passwd", REDL, 1),
                                          ("2000", "SGID", "grupo del directorio\nse hereda", BLUEL, 2),
                                          ("1000", "Sticky", "solo el dueño borra\ndrwxrwxrwt  /tmp", GREENL, 3)]):
        x = 20 + i * 430
        G.box(x, 70, 400, 260, t, g, f, size=40, sub=n + "\n" + ex, subsize=24)
    G.box(20, 380, 610, 200, "ACL", 4, CARD, size=32, sub="setfacl -m u:ana:rw fichero\ngetfacl · chattr +i (inmutable)", subsize=23)
    G.box(670, 380, 610, 200, "MAC", 5, NAVY, '#FFFFFF', size=32, sub="SELinux (RHEL) · AppArmor (Ubuntu, SUSE)", subsize=24)

def d_ntfs_share(G):
    G.text(640, 20, "Acceso por la red = el más restrictivo", 0, 32, 'x')
    G.box(60, 90, 520, 130, "Permiso de recurso compartido", 4, BLUEL, size=27, sub="Control total", subsize=26)
    G.box(700, 90, 520, 130, "Permiso NTFS", 4, GREENL, size=27, sub="Lectura", subsize=26)
    G.arrow(320, 230, 560, 330, 4); G.arrow(960, 230, 720, 330, 4)
    G.box(400, 340, 480, 110, "Efectivo: Lectura", 4, AMBL, size=34)
    G.box(60, 490, 370, 120, "DACL", 1, CARD, size=30, sub="quién accede", subsize=24)
    G.box(455, 490, 370, 120, "Denegar gana", 3, REDL, size=30, sub="sobre cualquier permitir", subsize=24)
    G.box(850, 490, 370, 120, "SACL", 1, CARD, size=30, sub="qué se audita", subsize=24)

def d_fhs(G):
    G.box(560, 10, 180, 70, "/", 0, NAVY, '#FFFFFF', size=40, mono=True)
    dirs = [("/etc", "configuración", 1), ("/var", "logs, colas", 1), ("/home", "usuarios", 2), ("/root", "superusuario", 2), ("/tmp", "temporales", 2),
            ("/bin /sbin", "esenciales", 3), ("/usr", "programas", 3), ("/opt", "terceros", 3), ("/dev", "dispositivos", 4), ("/proc /sys", "del núcleo", 4), ("/boot", "núcleo, GRUB", 4)]
    for i, (n, t, g) in enumerate(dirs):
        col, row = i % 4, i // 4
        x = 20 + col * 320; y = 140 + row * 160
        if row == 0: G.line([(650, 80), (650, 110), (x + 150, 110), (x + 150, y)], g, LINE, 3)
    for i, (n, t, g) in enumerate(dirs):
        col, row = i % 4, i // 4
        x = 20 + col * 320; y = 140 + row * 160
        G.box(x, y, 300, 120, n, g, BLUEL if g in (1, 3) else GREENL, size=30, mono=True, sub=t, subsize=23)

def d_lvm(G):
    for i in range(3):
        G.box(80 + i * 420, 470, 300, 120, f"/dev/sd{'abc'[i]}", 0, GREY, size=30, mono=True, sub="PV · pvcreate", subsize=22)
        G.arrow(230 + i * 420, 460, 640, 380, 0)
    G.box(240, 270, 800, 110, "VG  vg_datos", 0, BLUEL, size=34, sub="grupo de volúmenes · vgcreate / vgextend", subsize=22)
    for i, t in enumerate(["LV  lv_home", "LV  lv_var", "LV  lv_bd"]):
        G.box(100 + i * 400, 70, 320, 110, t, 0, AMBL, size=28, sub="lvcreate / lvextend", subsize=20)
        G.arrow(640, 260, 260 + i * 400, 190, 0)
    G.text(640, 20, "Discos físicos → grupo → volúmenes lógicos (ampliables en caliente)", 4, 26, 'b', MUTE)
    G.text(640, 625, "luego: mkfs · mount · /etc/fstab (por UUID) · xfs_growfs / resize2fs", 1, 24, 'b', BLUE)

# ---------------------------------------------------------------- PARTE 2
def d_paquetes(G):
    G.box(30, 30, 380, 150, "Repositorio", 5, GREY, size=32, sub="firmado con GPG", subsize=24)
    G.box(460, 30, 380, 150, "dnf · apt", 3, BLUEL, size=34, sub="resuelve dependencias", subsize=24)
    G.box(890, 30, 380, 150, "rpm · dpkg", 2, AMBL, size=34, sub="instala el paquete suelto", subsize=24)
    G.arrow(415, 105, 455, 105, 3); G.arrow(845, 105, 885, 105, 3)
    G.box(30, 250, 600, 140, "Familia Red Hat · SUSE", 1, CARD, size=30, sub=".rpm  ·  dnf (antes yum) · zypper", subsize=25)
    G.box(670, 250, 600, 140, "Familia Debian · Ubuntu", 1, CARD, size=30, sub=".deb  ·  apt", subsize=25)
    G.box(30, 440, 600, 150, "apt update", 4, GREENL, size=34, sub="actualiza la LISTA de paquetes", subsize=24)
    G.box(670, 440, 600, 150, "apt upgrade", 4, AMBL, size=34, sub="actualiza los PAQUETES instalados", subsize=24)

def d_parches(G):
    cx, cy, R = 470, 320, 230
    steps = ["Identificar", "Evaluar", "Probar", "Aprobar", "Desplegar", "Verificar"]
    for i, t in enumerate(steps):
        a = -math.pi / 2 + i * 2 * math.pi / 6
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        G.box(x - 105, y - 40, 210, 80, t, 3, BLUEL, size=26)
        a2 = a + 2 * math.pi / 12
        G.arrow(cx + (R - 10) * math.cos(a + 0.35), cy + (R - 10) * math.sin(a + 0.35), cx + (R - 10) * math.cos(a2 + 0.17), cy + (R - 10) * math.sin(a2 + 0.17), 3, head=12)
    G.text(cx, cy, "Gestión\nde parches", 3, 30, 'x')
    G.box(860, 40, 420, 120, "WSUS · ConfigMgr · Intune", 1, CARD, size=26)
    G.box(860, 190, 420, 120, "Patch Tuesday", 2, AMBL, size=30, sub="2.º martes de cada mes", subsize=24)
    G.box(860, 340, 420, 120, "CVSS · CVE · KEV", 4, GREENL, size=30, sub="prioriza por criticidad", subsize=22)
    G.box(860, 490, 420, 120, "ENS op.exp.4", 5, NAVY, '#FFFFFF', size=30, sub="nada fuera de soporte", subsize=22)

def d_senales(G):
    sig = [("1", "SIGHUP", "recargar configuración", 2), ("2", "SIGINT", "Ctrl+C", 2), ("9", "SIGKILL", "inmediata, no se captura", 1), ("15", "SIGTERM", "ordenada (por defecto)", 1)]
    for i, (n, s, t, g) in enumerate(sig):
        y = 20 + i * 105
        G.circle(80, y + 42, 42, n, g, REDL if n == "9" else AMBL if n == "15" else CARD, size=30)
        G.box(140, y, 560, 84, s, g, CARD, size=28, mono=True, sub=t, subsize=20)
    G.text(980, 40, "nice / renice", 3, 32, 'x')
    G.rect(700 + 60, 110, 480, 40, 3, GREY, 20)
    G.rect(760, 110, 120, 40, 3, REDL, 20)
    G.text(780, 180, "−20", 3, 30, 'x', RED); G.text(1220, 180, "19", 3, 30, 'x', GREEN)
    G.text(780, 220, "más prioridad", 3, 22, 'b', MUTE); G.text(1200, 220, "menos", 3, 22, 'b', MUTE)
    G.box(760, 290, 500, 130, "ps aux · top · htop", 0, CARD, size=28, mono=True, sub="ver procesos", subsize=22)
    G.box(760, 450, 500, 130, "lsof · uptime · vmstat", 4, GREENL, size=26, mono=True, sub="ficheros abiertos · carga 1-5-15 min", subsize=22)

def d_cron(G):
    f = [("30", "minuto", "0-59"), ("2", "hora", "0-23"), ("*", "día mes", "1-31"), ("*", "mes", "1-12"), ("1-5", "día semana", "0-7 (0 y 7 = dom.)")]
    for i, (v, n, r) in enumerate(f):
        x = 20 + i * 210
        G.box(x, 30, 190, 120, v, 1, AMBL if i < 2 else BLUEL, size=48, mono=True)
        G.text(x + 95, 185, n, 1, 26, 'x'); G.text(x + 95, 222, r, 1, 20, 'r', MUTE)
    G.box(1080, 30, 210, 120, "orden", 1, NAVY, '#FFFFFF', size=30, mono=True)
    G.box(20, 290, 1270, 85, "30 2 * * 1-5   →   a las 2:30, de lunes a viernes", 2, CARD, size=30, mono=True)
    G.box(20, 395, 1270, 85, "10 4 1 * *   →   a las 4:10 del día 1 de cada mes", 3, CARD, size=30, mono=True)
    G.box(20, 500, 1270, 85, "0 */4 * * 3,7   →   cada 4 h, miércoles y domingos", 4, CARD, size=30, mono=True)
    G.text(640, 620, "crontab -e  ·  at (una vez)  ·  anacron  ·  systemd .timer", 5, 24, 'b', BLUE)

def d_syslog(G):
    lv = ["emerg", "alert", "crit", "err", "warning", "notice", "info", "debug"]
    for i, t in enumerate(lv):
        y = 20 + i * 75
        sh = int(220 * (1 - i / 9))
        G.box(40, y, 120, 62, str(i), 2, NAVY if i < 4 else BLUEL, '#FFFFFF' if i < 4 else INK, size=30, r=6)
        G.box(180, y, 300 + sh, 62, t, 2, REDL if i < 4 else CARD, size=27, mono=True, r=6)
    G.text(380, 630, "RFC 5424 · 0 = más grave", 2, 22, 'b', MUTE)
    G.box(800, 40, 480, 150, "journalctl · rsyslog", 1, BLUEL, size=30, sub="/var/log/messages · syslog", subsize=24)
    G.box(800, 220, 480, 150, "secure · auth.log", 1, CARD, size=30, sub="autenticación (RHEL · Debian)", subsize=24)
    G.box(800, 400, 480, 180, "logrotate → SIEM", 3, GREENL, size=30, sub="Wazuh · Splunk · auditd", subsize=24)

def d_redir(G):
    G.box(20, 60, 300, 120, "cat log", 1, BLUEL, size=34, mono=True)
    G.arrow(325, 120, 445, 120, 1, label="|")
    G.box(450, 60, 330, 120, "grep error", 1, BLUEL, size=34, mono=True)
    G.arrow(785, 120, 905, 120, 2, label=">")
    G.box(910, 60, 370, 120, "errores.txt", 2, AMBL, size=34, mono=True)
    G.text(640, 230, "la tubería pasa la salida de una orden a la siguiente", 1, 24, 'b', MUTE)
    for i, (op, t, g) in enumerate([(">", "sobrescribe", 2), (">>", "añade al final", 2), ("2>", "redirige errores", 2), ("ln -s", "enlace simbólico", 3), ("$?", "0 = éxito", 5)]):
        G.box(20 + i * 255, 300, 240, 140, op, g, NAVY if i < 3 else GREENL, '#FFFFFF' if i < 3 else INK, size=40, mono=True, sub=t, subsize=22)
    G.box(20, 490, 1260, 100, "grep · sed · awk · find · tar -czvf  ·  ssh con claves (PermitRootLogin no)", 4, CARD, size=27)

def d_ps(G):
    G.text(320, 20, "bash: pasa TEXTO", 1, 30, 'x')
    G.box(20, 70, 280, 100, "ps", 1, GREY, size=34, mono=True); G.arrow(305, 120, 355, 120, 1)
    G.box(360, 70, 280, 100, "texto", 1, CARD, size=30)
    G.text(960, 20, "PowerShell: pasa OBJETOS .NET", 1, 30, 'x')
    G.box(660, 70, 290, 100, "Get-Process", 1, BLUEL, size=28, mono=True); G.arrow(955, 120, 1005, 120, 1)
    G.box(1010, 60, 280, 120, "objeto", 1, AMBL, size=30, sub=".Name .CPU .Id", subsize=22)
    G.box(20, 250, 600, 150, "Verbo-Sustantivo", 3, CARD, size=32, sub="Get-Service · New-ADUser · Where-Object", subsize=23)
    G.box(660, 250, 630, 150, "5.1 (Windows) · 7 (libre)", 2, CARD, size=30, sub="multiplataforma", subsize=24)
    G.box(20, 440, 600, 150, "Remoting", 4, GREENL, size=32, sub="Invoke-Command · Enter-PSSession", subsize=23)
    G.box(660, 440, 630, 150, "RemoteSigned · DSC · JEA", 5, NAVY, '#FFFFFF', size=30)

def d_dit(G):
    G.box(520, 10, 260, 80, "dc=es", 0, NAVY, '#FFFFFF', size=30, mono=True)
    G.box(500, 130, 300, 80, "dc=ministerio", 0, NAVY, '#FFFFFF', size=28, mono=True)
    G.arrow(650, 95, 650, 125, 0)
    for i, t in enumerate(["ou=Informática", "ou=Personal", "ou=Equipos"]):
        G.box(80 + i * 400, 260, 340, 80, t, 0, BLUEL, size=27, mono=True)
        G.line([(650, 210), (650, 235), (250 + i * 400, 235), (250 + i * 400, 260)], 0, LINE, 3)
    G.box(60, 400, 380, 80, "cn=Ana López", 3, AMBL, size=28, mono=True)
    G.line([(250, 340), (250, 400)], 3, LINE, 3)
    G.box(20, 520, 1260, 100, "DN: cn=Ana López,ou=Informática,dc=ministerio,dc=es", 3, CARD, size=30, mono=True)
    G.box(500, 380, 780, 120, "LDAPv3 · 389 / 636 (LDAPS)", 1, GREENL, size=30, sub="bind · search · add · modify · LDIF", subsize=22)
    G.text(890, 630, "deriva de X.500 (UIT)", 2, 24, 'b', MUTE)

def d_ad(G):
    G.rect(10, 10, 1280, 620, 0, '#EEF3F8', 24); G.text(120, 45, "Bosque", 3, 32, 'x', BLUE)
    G.text(980, 45, "límite de seguridad · esquema · catálogo global", 3, 22, 'b', MUTE)
    G.rect(40, 90, 760, 520, 2, '#E3ECF6', 20); G.text(150, 122, "Árbol", 2, 28, 'x', BLUE)
    G.text(550, 122, "ministerio.es · madrid.ministerio.es", 2, 21, 'b', MUTE)
    G.box(70, 160, 700, 420, "", 1, CARD, r=18)
    G.text(240, 190, "Dominio", 1, 30, 'x')
    G.text(590, 190, "ministerio.es", 1, 24, 'm', MUTE)
    for i, t in enumerate(["OU Informática", "OU Personal"]):
        G.box(100 + i * 330, 240, 300, 150, t, 4, AMBL, size=26, sub="usuarios · equipos · GPO", subsize=20)
    for i in range(3):
        G.box(110 + i * 210, 440, 190, 100, "DC", 5, NAVY, '#FFFFFF', size=28, sub="NTDS.dit", subsize=20)
    G.box(840, 120, 420, 230, "Otro árbol", 3, CARD, size=30, sub="otroespacio.es (comparte esquema)", subsize=22)
    G.box(840, 390, 420, 200, "Confianzas", 3, GREENL, size=28, sub="transitivas y bidireccionales", subsize=22)

def d_fsmo(G):
    G.rect(20, 20, 560, 600, 0, '#EEF3F8', 20); G.text(300, 60, "Bosque: 2", 0, 34, 'x', BLUE)
    G.box(60, 120, 480, 180, "Maestro de esquema", 1, BLUEL, size=30)
    G.box(60, 340, 480, 180, "Maestro de nomenclatura de dominios", 2, BLUEL, size=30)
    G.rect(620, 20, 660, 600, 0, '#F3F7EF', 20); G.text(950, 60, "Dominio: 3", 0, 34, 'x', GREEN)
    G.box(660, 110, 580, 140, "Maestro RID", 3, GREENL, size=30, sub="bloques de RID para los SID", subsize=22)
    G.box(660, 270, 580, 160, "Emulador de PDC", 4, AMBL, size=30, sub="hora del dominio · contraseñas · bloqueos", subsize=22)
    G.box(660, 450, 580, 140, "Maestro de infraestructura", 5, GREENL, size=30, sub="referencias a otros dominios", subsize=22)

def d_kerberos(G):
    G.box(20, 200, 240, 160, "Cliente", 0, GREY, size=34)
    G.rect(420, 10, 420, 540, 0, '#EEF3F8', 20); G.text(630, 45, "KDC (controlador de dominio)", 0, 24, 'x', BLUE)
    G.box(450, 80, 360, 160, "AS", 1, BLUEL, size=40, sub="autenticación", subsize=24)
    G.box(450, 360, 360, 160, "TGS", 1, BLUEL, size=40, sub="concesión de tickets", subsize=24)
    G.box(1030, 200, 250, 160, "Servicio", 1, GREENL, size=34, sub="servidor de ficheros…", subsize=20)
    G.arrow(265, 230, 440, 160, 1, label="1. TGT")
    G.arrow(265, 330, 440, 440, 1, label="2. ticket")
    G.arrow(265, 280, 1020, 280, 1, label="3. presenta el ticket")
    G.text(140, 420, "puerto 88", 1, 26, 'b', MUTE)
    G.text(140, 465, "desfase ≤ 5 min", 2, 26, 'b', RED)
    G.box(20, 575, 600, 60, "DNS: registros SRV localizan los DC", 3, CARD, size=24)
    G.box(660, 575, 620, 60, "GPO: Local → Sitio → Dominio → OU", 4, AMBL, size=24)

def d_lsdou(G):
    steps = [("L", "Local", 1), ("S", "Sitio", 2), ("D", "Dominio", 3), ("OU", "Unidad organizativa", 4)]
    for i, (l, t, g) in enumerate(steps):
        x = 20 + i * 240; y = 400 - i * 110
        G.box(x, y, 215, 170 + i * 110, l, 0, [GREY, BLUEL, BLUEL, AMBL][i], size=54, wt='x', sub=t, subsize=21)
        if i < 3: G.arrow(x + 215, y + 40, x + 245, y - 50, 0)
    G.text(1145, 90, "La última\nprevalece", 2, 32, 'x', BLUE)
    G.box(1000, 200, 290, 120, "Bloquear herencia", 3, CARD, size=26)
    G.box(1000, 350, 290, 120, "Exigida (enforced)", 3, REDL, size=26, sub="no se puede sobrescribir", subsize=20)
    G.box(1000, 500, 290, 110, "gpupdate /force", 0, NAVY, '#FFFFFF', size=26, mono=True)

def d_niveles(G):
    G.d.polygon([G.P(640, 20), G.P(1000, 610), G.P(280, 610)], fill='#EEF3F8')
    G.box(520, 90, 240, 130, "Nivel 0", 5, REDL, size=30, sub="DC e identidad", subsize=21)
    G.box(430, 270, 420, 130, "Nivel 1", 5, AMBL, size=30, sub="servidores y aplicaciones", subsize=22)
    G.box(330, 450, 620, 130, "Nivel 2", 5, BLUEL, size=30, sub="puestos y usuarios", subsize=22)
    G.box(1010, 60, 280, 240, "Ataques", 4, REDL, size=30, sub="pass-the-hash · Kerberoasting · Golden Ticket (krbtgt)", subsize=21)
    G.box(1010, 340, 280, 260, "Defensas", 5, GREENL, size=30, sub="PAW · LAPS · PingCastle · BloodHound", subsize=22)
    G.box(10, 60, 260, 250, "Entra ID", 3, BLUEL, size=30, sub="+ Entra Connect · acceso condicional · MFA", subsize=21)
    G.box(10, 340, 260, 260, "Grupos", 1, CARD, size=30, sub="dominio local · global · universal", subsize=22)

def d_capas(G):
    cx, cy = 640, 320
    layers = [(300, "Red: cortafuegos (nftables, firewalld)", GREY, 3), (240, "Arranque: Secure Boot · cifrado LUKS/BitLocker", '#E3ECF6', 4),
              (180, "Cuentas: mínimo privilegio · MFA", BLUEL, 2), (120, "Instalación mínima · parches", GREENL, 1), (60, "Datos", AMBL, 0)]
    for r, t, f, g in layers:
        G.circle(cx, cy, r, '', g, f)
    for r, t, f, g in layers:
        G.text(cx, cy - r + 28 if r > 60 else cy, t, g, 22 if r > 60 else 28, 'b')
    G.text(130, 300, "Defensa\nen\nprofundidad", 0, 30, 'x', BLUE)
    G.box(1000, 200, 290, 240, "Desactivar", 5, REDL, size=28, sub="Telnet · FTP · SMBv1 · NTLMv1 · TLS 1.0/1.1", subsize=22)

def d_web(G):
    G.box(20, 220, 200, 140, "Cliente", 0, GREY, size=30)
    G.box(300, 190, 290, 200, "Proxy inverso", 2, BLUEL, size=30, sub="Nginx · TLS 1.3 · HSTS · caché", subsize=22)
    G.box(670, 190, 300, 200, "Servidor de aplicaciones", 5, AMBL, size=28, sub="Tomcat · WildFly · WebLogic", subsize=22)
    G.box(1050, 220, 230, 140, "Base de datos", 0, GREY, size=28)
    G.arrow(225, 290, 295, 290, 2, label="HTTPS"); G.arrow(595, 290, 665, 290, 5); G.arrow(975, 290, 1045, 290, 5, label="pool")
    G.box(20, 450, 400, 150, "Apache httpd", 1, CARD, size=30, sub="prefork · worker · event · .htaccess", subsize=21)
    G.box(450, 450, 400, 150, "IIS · Caddy", 3, CARD, size=30, sub="application pools · HTTPS automático", subsize=21)
    G.box(880, 450, 400, 150, "Let's Encrypt (ACME)", 4, GREENL, size=28, sub="renovación automática", subsize=22)
    G.text(820, 120, "-Xms / -Xmx (memoria de la JVM)", 5, 24, 'm', MUTE)

def d_ciclo(G):
    steps = ["Planificar", "Adquirir", "Instalar", "Operar", "Migrar", "Retirar"]
    for i, t in enumerate(steps):
        G.box(10 + i * 215, 40, 195, 100, t, 1, BLUEL if i < 5 else REDL, size=28)
        if i < 5: G.arrow(10 + i * 215 + 198, 90, 10 + (i + 1) * 215 - 3, 90, 1, head=12)
    G.text(160, 220, "Microsoft (servidores)", 2, 26, 'x', INK, 'lm')
    G.rect(470, 200, 500, 50, 2, BLUEL, 8); G.text(720, 225, "5 años estándar", 2, 24, 'b')
    G.rect(970, 200, 310, 50, 2, AMBL, 8); G.text(1125, 225, "+5 ampliado", 2, 24, 'b')
    G.text(160, 300, "RHEL", 2, 26, 'x', INK, 'lm')
    G.rect(470, 275, 810, 50, 2, GREENL, 8); G.text(875, 300, "10 años por versión", 2, 24, 'b')
    G.box(10, 380, 410, 200, "SAM", 3, CARD, size=34, sub="ISO/IEC 19770 · inventario y licencias", subsize=22)
    G.box(450, 380, 410, 200, "Software libre", 4, GREENL, size=30, sub="Ley 40/2015 arts. 157-158 · CTT · EUPL", subsize=22)
    G.box(890, 380, 400, 200, "Acuerdos marco", 5, AMBL, size=30, sub="DG de Racionalización y Centralización", subsize=22)

DIAG = {
 'Software de base': d_software_base, 'El sistema operativo: dos visiones': d_dos_visiones, 'Núcleo, modos y llamadas al sistema': d_anillos,
 'Arquitecturas del núcleo': d_nucleos, 'Gestión de procesos': d_estados, 'Planificación de la CPU': d_planif,
 'Sincronización e interbloqueos': d_interbloqueo, 'Gestión de la memoria': d_memoria, 'Familia Unix': d_unix,
 'Distribuciones Linux': d_distros, 'Microsoft Windows': d_windows, 'Arranque: firmware y particiones': d_mbr_gpt,
 'Arranque: cargador, núcleo e init': d_boot, 'systemd': d_targets, 'Usuarios en Linux': d_passwd, 'Permisos en Linux': d_rwx,
 'Leer la salida de ls -l': d_lsl, 'Permisos especiales, ACL y MAC': d_especiales, 'Permisos en Windows': d_ntfs_share,
 'Jerarquía de directorios (FHS)': d_fhs, 'Montaje y LVM': d_lvm,
 'Paquetes en Linux': d_paquetes, 'Software y parches en Windows': d_parches, 'Procesos y señales en Linux': d_senales,
 'Tareas programadas: cron': d_cron, 'Registros en Linux': d_syslog, 'Shell y scripts': d_redir, 'PowerShell': d_ps,
 'Servicios de directorio y LDAP': d_dit, 'Active Directory: estructura': d_ad, 'Los cinco roles FSMO': d_fsmo,
 'Kerberos, DNS y GPO': d_kerberos, 'Directivas de grupo en detalle': d_lsdou, 'Grupos, nube y seguridad de AD': d_niveles,
 'Bastionado (hardening)': d_capas, 'Servidores web y de aplicaciones': d_web, 'Ciclo de vida y licencias': d_ciclo,
}
