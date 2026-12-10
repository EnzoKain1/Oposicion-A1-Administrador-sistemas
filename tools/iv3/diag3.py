# Esquemas del tema IV.3
from diag import G, fnt, INK, MUTE, LINE, CARD, AMBER, BLUE, BLUEL, GREEN, GREENL, RED, REDL, AMBL, GREY, NAVY
import math

def m_ambito(G):
    G.circle(640, 300, 120, "Mantenimiento", 0, NAVY, '#FFFFFF', size=28)
    items = [("Equipos", "servidores · PC · impresoras", 1, -150), ("Comunicaciones", "switches · routers · firewalls", 2, -90),
             ("Almacenamiento", "cabinas · cintas", 2, -30), ("Software", "SO · aplicaciones", 2, 30),
             ("Instalaciones CPD", "electricidad · clima · incendios", 3, 90), ("Objetivos", "disponibilidad · vida útil · coste", 4, 150)]
    for t, s, g, a in items:
        x = 640 + 420 * math.cos(math.radians(a)); y = 300 + 240 * math.sin(math.radians(a))
        G.line([(640 + 120 * math.cos(math.radians(a)), 300 + 120 * math.sin(math.radians(a))), (x, y)], g, LINE, 3)
        G.box(x - 170, y - 55, 340, 110, t, g, BLUEL if g < 3 else (AMBL if g == 3 else GREENL), size=26, sub=s, subsize=20)
    G.box(390, 560, 500, 70, "Seguridad · normativa · garantías", 5, CARD, size=24)

def m_fiab(G):
    G.line([(30, 140), (1250, 140)], 0, INK, 4)
    segs = [(30, 330, GREENL, "funciona"), (330, 450, REDL, "reparación"), (450, 900, GREENL, "funciona"), (900, 1010, REDL, "reparación"), (1010, 1250, GREENL, "funciona")]
    for a, b, f, t in segs:
        G.rect(a, 100, b - a, 80, 0, f, 6); G.text((a + b) / 2, 140, t, 0, 22, 'b', MUTE)
    G.arrow(330, 230, 900, 230, 1, both=True, label="MTBF (tiempo entre fallos)")
    G.arrow(900, 300, 1010, 300, 2, both=True); G.text(955, 340, "MTTR", 2, 26, 'x', RED)
    G.text(1100, 230, "λ = 1/MTBF", 1, 24, 'b', BLUE)
    G.box(250, 400, 780, 120, "D = MTBF / (MTBF + MTTR)", 3, NAVY, '#FFFFFF', size=40)
    G.box(40, 550, 590, 80, "↑ MTBF: calidad · preventivo · entorno", 4, GREENL, size=24)
    G.box(650, 550, 590, 80, "↓ MTTR: repuestos · soporte · redundancia", 4, AMBL, size=24)

def m_nueves(G):
    rows = [("99 %", "87,6 horas", 1, 1.0), ("99,9 %", "8,76 horas", 2, 0.42), ("99,99 %", "52,6 minutos", 3, 0.17), ("99,999 %", "5,26 minutos", 4, 0.06)]
    G.text(640, 25, "Inactividad al año", 0, 30, 'x')
    for i, (a, b, g, w) in enumerate(rows):
        y = 80 + i * 135
        G.box(30, y, 240, 110, a, g, NAVY, '#FFFFFF', size=36)
        G.rect(300, y + 25, 700 * w, 60, g, REDL if i == 0 else AMBL, 10)
        G.text(1040 if w < 0.9 else 1010, y + 55, b, g, 32, 'x', INK, 'lm')
    G.text(640, 625, "cada nueve más divide la parada entre 10", 4, 24, 'b', BLUE)

def m_serie(G):
    G.text(320, 25, "Serie", 1, 32, 'x')
    G.box(30, 70, 220, 110, "A 99 %", 1, BLUEL, size=28); G.box(380, 70, 220, 110, "B 99 %", 1, BLUEL, size=28)
    G.arrow(255, 125, 375, 125, 1)
    G.box(30, 220, 570, 100, "D = 0,99 × 0,99 ≈ 98 %", 1, REDL, size=28, sub="menor que cada uno", subsize=20)
    G.text(960, 25, "Paralelo", 2, 32, 'x')
    G.box(850, 60, 220, 100, "A 99 %", 2, BLUEL, size=28); G.box(850, 180, 220, 100, "B 99 %", 2, BLUEL, size=28)
    G.line([(730, 170), (790, 170), (790, 110), (845, 110)], 2, MUTE, 4); G.line([(790, 170), (790, 230), (845, 230)], 2, MUTE, 4)
    G.line([(1075, 110), (1130, 110), (1130, 230), (1075, 230)], 2, MUTE, 4)
    G.box(680, 310, 580, 100, "D = 1 − 0,01 × 0,01", 3, GREENL, size=28, sub="= 99,99 %", subsize=26)
    G.box(30, 460, 1230, 160, "SPOF: punto único de fallo", 4, AMBL, size=34, sub="se elimina con redundancia: fuentes · RAID · enlaces agregados · clúster · doble SAI", subsize=24)

def m_banera(G):
    G.line([(80, 40), (80, 520), (1240, 520)], 0, INK, 4)
    G.text(60, 280, "λ", 0, 34, 'x', INK)
    G.text(660, 560, "tiempo", 0, 24, 'b', MUTE)
    pts1 = [(90 + i * 3, 80 + 330 * (1 - math.exp(-i / 35))) for i in range(100)]
    G.line(pts1, 1, RED, 6)
    G.line([(390, 410), (900, 410)], 2, BLUE, 6)
    pts3 = [(900 + i * 3, 410 - 0.025 * i * i) for i in range(110)]
    G.line(pts3, 3, RED, 6)
    G.box(100, 440 - 380, 300, 90, "Mortalidad infantil", 1, REDL, size=24, sub="burn-in · garantía", subsize=19)
    G.box(500, 300, 300, 90, "Vida útil", 2, BLUEL, size=26, sub="fallos aleatorios", subsize=19)
    G.box(920, 60, 300, 90, "Desgaste", 3, REDL, size=26, sub="renovar", subsize=19)
    G.text(660, 610, "el software no se desgasta: se deteriora con los cambios", 4, 24, 'b', BLUE)

def m_tipos(G):
    G.line([(40, 200), (1240, 200)], 0, INK, 4)
    G.circle(640, 200, 26, '', 0, RED); G.text(640, 140, "FALLO", 0, 30, 'x', RED)
    G.box(700, 250, 540, 140, "Correctivo", 1, REDL, size=34, sub="después · reactivo", subsize=22)
    G.box(700, 410, 540, 110, "inmediato o diferido · run-to-failure", 2, CARD, size=24)
    G.box(40, 250, 560, 140, "Preventivo", 3, GREENL, size=34, sub="antes · a intervalos · planificado", subsize=22)
    for i in range(5): G.rect(80 + i * 110, 185, 14, 30, 3, GREEN, 3)
    G.box(40, 410, 560, 110, "filtros · baterías SAI 3-5 años · firmware · parches", 4, CARD, size=22)
    G.box(40, 545, 1200, 80, "Riesgo del preventivo: sobremantenimiento", 5, AMBL, size=26)

def m_predictivo(G):
    G.line([(80, 40), (80, 470), (1240, 470)], 0, INK, 4)
    G.text(200, 30, "estado del equipo", 0, 22, 'b', MUTE)
    pts = [(80 + i * 10, 90 + 0.00045 * (i * 10) ** 2) for i in range(92)]
    G.line(pts, 1, BLUE, 6)
    G.circle(680, 90 + 0.00045 * 600 ** 2, 16, '', 1, AMBER); G.text(700, 215, "P: fallo potencial", 1, 22, 'b', MUTE, 'lm')
    G.circle(990, 90 + 0.00045 * 910 ** 2, 16, '', 1, RED); G.text(1020, 455, "F: fallo", 1, 22, 'b', RED, 'lm')
    G.arrow(860, 300, 860, 365, 1, label=None); G.text(860, 275, "intervenir aquí", 1, 22, 'x', GREEN)
    for i, t in enumerate(["S.M.A.R.T.", "SSD: TBW", "Temperatura", "ECC", "Termografía"]):
        G.box(30 + i * 250, 520, 230, 90, t, 2 if i < 2 else 3, GREENL if i < 2 else BLUEL, size=24)
    G.box(130, 70, 330, 90, "AIOps · call home", 4, AMBL, size=24)
    G.box(130, 180, 330, 90, "Proactivo: causa raíz", 5, CARD, size=24)

def m_niveles(G):
    G.box(30, 30, 400, 120, "Adaptativo / perfectivo", 1, BLUEL, size=26, sub="ampliaciones y mejoras", subsize=20)
    G.box(450, 30, 400, 120, "Técnico-legal", 2, AMBL, size=28, sub="empresas habilitadas · OCA", subsize=20)
    for i, (t, s) in enumerate([("RIPCI", "RD 513/2017"), ("REBT", "RD 842/2002"), ("RITE", "RD 1027/2007")]):
        G.box(870 + i * 135, 30, 125, 120, t, 3, NAVY, '#FFFFFF', size=24, sub=s, subsize=15)
    G.box(30, 165, 400, 85, "De uso", 4, GREY, size=26, sub="tóner · limpieza", subsize=18)
    labels = ["Usuario", "Técnico", "Especialista", "Fabricante", "Fábrica"]
    for i, t in enumerate(labels):
        G.box(80 + i * 230, 560 - (i + 1) * 60, 210, (i + 1) * 60, "", 5, [GREY, BLUEL, BLUEL, AMBL, REDL][i])
        G.text(185 + i * 230, 560 - (i + 1) * 60 + 30, f"Nivel {i+1}", 5, 24, 'x')
        G.text(185 + i * 230, 595, t, 5, 22, 'b', MUTE)

def m_tpm(G):
    G.box(30, 30, 600, 280, "TPM", 1, NAVY, '#FFFFFF', size=50, sub="Nakajima · Japón años 70\ntodo el personal · indicador OEE", subsize=24)
    for i, t in enumerate(["0 averías", "0 defectos", "0 accidentes"]):
        G.box(30 + i * 205, 330, 190, 80, t, 1, GREENL, size=24)
    G.box(660, 30, 600, 280, "RCM", 2, BLUEL, size=50, sub="estrategia según modos de fallo\ny consecuencias · AMFE", subsize=24)
    G.box(660, 330, 600, 80, "predictivo solo si intervalo P-F > inspección", 3, AMBL, size=22)
    G.text(640, 470, "Estrategia: combinar según criticidad", 4, 28, 'x')
    G.box(30, 510, 600, 100, "Servidores y CPD: preventivo + predictivo", 4, GREENL, size=24)
    G.box(660, 510, 600, 100, "Periféricos no críticos: correctivo", 4, GREY, size=24)

def m_puesto(G):
    G.box(30, 40, 260, 160, "PC averiado", 1, REDL, size=28)
    G.box(470, 40, 260, 160, "Equipo de reserva", 1, GREENL, size=26)
    G.arrow(295, 120, 465, 120, 1, both=True, label="swap")
    G.box(870, 40, 380, 160, "Preventivo", 2, BLUEL, size=28, sub="SO · EDR · BIOS/UEFI · discos · baterías", subsize=20)
    G.box(30, 250, 700, 130, "Gestión centralizada", 3, AMBL, size=30, sub="Intune · Configuration Manager · GLPI · imágenes", subsize=22)
    G.box(870, 250, 380, 130, "Renovación", 4, GREY, size=30, sub="cada 4 a 6 años", subsize=24)
    G.box(30, 430, 380, 170, "CPD", 5, NAVY, '#FFFFFF', size=32, sub="escritorios virtuales", subsize=20)
    G.box(870, 430, 380, 170, "Cliente ligero", 5, CARD, size=28)
    G.arrow(415, 515, 865, 515, 5, both=True, label="VDI: Citrix · Horizon · AVD · Windows 365")

def m_bmc(G):
    G.rect(30, 40, 620, 560, 0, '#EEF3F8', 20); G.text(340, 75, "Servidor", 0, 28, 'x', BLUE)
    G.box(70, 120, 540, 140, "Sistema operativo", 0, REDL, size=28, sub="caído", subsize=22)
    G.box(70, 300, 540, 140, "BMC", 1, NAVY, '#FFFFFF', size=40, sub="IPMI · Redfish", subsize=22)
    G.box(70, 470, 260, 100, "Fuentes ×2", 5, GREENL, size=24); G.box(350, 470, 260, 100, "Discos hot swap", 5, GREENL, size=22)
    G.box(830, 40, 420, 100, "Red de gestión", 1, GREY, size=26)
    G.arrow(615, 370, 825, 100, 1, label="fuera de banda")
    for i, t in enumerate(["iLO · HPE", "iDRAC · Dell", "XClarity · Lenovo", "CIMC · Cisco"]):
        G.box(830 + (i % 2) * 215, 170 + (i // 2) * 90, 205, 80, t, 2, CARD, size=21)
    G.box(830, 370, 420, 110, "Consola · encendido · medios · sensores", 3, BLUEL, size=22)
    G.box(830, 500, 420, 100, "Firmware: matriz de compatibilidad", 4, AMBL, size=22)

def m_inventario(G):
    G.box(30, 40, 380, 160, "Red", 1, BLUEL, size=30, sub="parches · Oxidized/RANCID · fin de vida", subsize=20)
    G.box(450, 40, 380, 160, "Impresión MPS", 2, AMBL, size=30, sub="pago por página · tarjeta o PIN", subsize=20)
    G.box(330, 260, 620, 170, "ITAM / CMDB", 3, NAVY, '#FFFFFF', size=40, sub="ubicación · usuario · garantía · contratos · historial", subsize=22)
    G.box(30, 300, 260, 100, "Etiquetas · RFID", 4, CARD, size=24); G.box(990, 300, 260, 100, "Descubrimiento", 4, CARD, size=24)
    G.arrow(295, 350, 325, 350, 4); G.arrow(985, 350, 955, 350, 4)
    G.box(330, 480, 620, 110, "ENS op.exp.1: inventario de activos", 5, GREENL, size=28)
    G.box(870, 40, 380, 160, "SNMP", 1, GREY, size=30, sub="supervisión", subsize=20)

def m_retirada(G):
    G.box(450, 20, 380, 110, "Fin de vida útil", 0, GREY, size=30)
    G.text(640, 170, "CCN-STIC 305", 1, 30, 'x', BLUE)
    met = [("Sobrescritura", "HDD"), ("Borrado criptográfico", "destruir la clave"), ("Secure Erase / Sanitize", "SSD"), ("Desmagnetización", ""), ("Trituración", "+ certificado")]
    for i, (t, s) in enumerate(met):
        G.box(20 + i * 252, 210, 236, 140, t, 2, [BLUEL, BLUEL, BLUEL, AMBL, REDL][i], size=22, sub=s, subsize=18)
    G.box(250, 400, 780, 90, "ENS mp.si.5", 3, NAVY, '#FFFFFF', size=32)
    G.box(30, 530, 600, 90, "RAEE · RD 110/2015", 4, GREENL, size=26)
    G.box(650, 530, 600, 90, "Reutilización · donación", 4, GREENL, size=26)

def m_energia(G):
    G.box(20, 40, 180, 100, "Red A", 1, GREY, size=26); G.box(20, 180, 180, 100, "Red B", 1, GREY, size=26)
    G.box(20, 400, 180, 130, "Grupo electrógeno", 4, AMBL, size=22)
    G.box(300, 100, 220, 140, "Cuadro", 1, CARD, size=26, sub="termografía", subsize=18)
    G.arrow(205, 90, 295, 140, 1); G.arrow(205, 230, 295, 200, 1); G.arrow(205, 465, 380, 245, 4, label="arranca")
    G.box(620, 40, 300, 120, "SAI 1", 2, NAVY, '#FFFFFF', size=30, sub="online doble conversión", subsize=18)
    G.box(620, 200, 300, 120, "SAI 2", 3, NAVY, '#FFFFFF', size=30, sub="2N", subsize=18)
    G.arrow(525, 150, 615, 100, 2); G.arrow(525, 190, 615, 260, 3)
    G.box(1020, 90, 240, 180, "Bastidor", 5, BLUEL, size=28, sub="PDU A + PDU B", subsize=20)
    G.arrow(925, 100, 1015, 150, 2); G.arrow(925, 260, 1015, 210, 3)
    G.box(300, 400, 960, 130, "Tipos: offline · line-interactive · online (aísla la carga)", 2, CARD, size=26)
    G.text(780, 580, "baterías · pruebas de autonomía · bypass · N+1 / 2N", 3, 22, 'b', MUTE)

def m_clima(G):
    for i in range(4):
        x = 120 + i * 290
        G.rect(x, 140, 160, 300, 0, NAVY, 8); G.text(x + 80, 290, "rack", 0, 22, 'b', '#FFFFFF')
    for i in range(3):
        x = 280 + i * 290; cold = i % 2 == 0
        G.rect(x, 140, 130, 300, 4, BLUEL if cold else REDL, 4)
        G.text(x + 65, 470, "frío" if cold else "caliente", 4, 22, 'x', BLUE if cold else RED)
    G.box(30, 20, 300, 90, "CRAC / CRAH", 1, GREY, size=26)
    G.box(360, 20, 300, 90, "Free cooling", 1, GREENL, size=26)
    G.box(700, 20, 560, 90, "ASHRAE: 18-27 °C en la entrada", 2, AMBL, size=26)
    G.box(30, 520, 600, 90, "Humedad: sin condensación ni estática", 3, CARD, size=24)
    G.box(660, 520, 600, 90, "Filtros · detección de fugas", 5, CARD, size=24)

def m_incendios(G):
    G.box(30, 30, 600, 150, "Detección", 1, AMBL, size=32, sub="humo · inteligentes · por aspiración (precoz)", subsize=22)
    G.box(30, 220, 600, 190, "Gases inertes", 2, GREENL, size=32, sub="IG-541 Inergen · IG-55 Argonita · nitrógeno\nreducen el oxígeno", subsize=22)
    G.box(660, 220, 600, 190, "Agentes químicos", 3, BLUEL, size=32, sub="FM-200 (en eliminación)\nNovec 1230 (3M dejó de fabricarlo en 2025)", subsize=22)
    G.box(660, 30, 600, 150, "Gases limpios", 2, CARD, size=32, sub="sin dañar equipos ni dejar residuos", subsize=22)
    G.box(30, 450, 600, 150, "Agua convencional", 4, REDL, size=30, sub="desaconsejada en salas de equipos", subsize=22)
    G.box(660, 450, 600, 150, "Extintores CO₂ · RIPCI", 4, CARD, size=30, sub="agua nebulizada · empresas habilitadas", subsize=22)

def m_pue(G):
    G.box(30, 30, 380, 160, "Accesos", 1, CARD, size=30, sub="tarjeta · biometría · esclusas · CCTV", subsize=20)
    G.box(450, 30, 380, 160, "Cableado", 2, CARD, size=30, sub="etiquetado · U · suelo técnico", subsize=20)
    G.box(870, 30, 380, 160, "DCIM · BMS", 3, BLUEL, size=30, sub="CPD · edificio", subsize=20)
    G.box(250, 230, 780, 120, "PUE = energía total / energía TI", 4, NAVY, '#FFFFFF', size=38)
    G.rect(250, 380, 780, 50, 4, AMBL, 8); G.rect(250, 380, 560, 50, 4, BLUEL, 8)
    G.text(530, 405, "TI", 4, 22, 'x'); G.text(920, 405, "clima, pérdidas…", 4, 20, 'b', MUTE)
    G.text(640, 455, "ideal = 1", 4, 24, 'x', GREEN)
    G.box(30, 500, 1220, 110, "ENS mp.if: áreas · acondicionamiento · energía de respaldo · incendios · inundaciones", 5, GREENL, size=24)

def m_contrato(G):
    G.box(30, 30, 380, 130, "Medios propios", 1, CARD, size=28)
    G.box(450, 30, 380, 130, "Externalizado", 1, CARD, size=28, sub="fabricante o terceros", subsize=20)
    G.box(870, 30, 380, 130, "Mixto", 1, GREENL, size=30, sub="lo habitual en la AGE", subsize=20)
    G.box(30, 200, 380, 120, "8×5", 2, GREY, size=40); G.box(450, 200, 380, 120, "24×7", 2, NAVY, '#FFFFFF', size=40)
    G.line([(40, 420), (1240, 420)], 3, INK, 4)
    G.circle(60, 420, 14, '', 3, RED); G.text(60, 380, "aviso", 3, 22, 'b', MUTE)
    G.circle(300, 420, 14, '', 3, AMBER); G.text(300, 380, "respuesta", 3, 22, 'b', MUTE)
    G.circle(700, 420, 14, '', 3, BLUE); G.text(700, 380, "intervención in situ", 3, 22, 'b', MUTE)
    G.circle(1200, 420, 14, '', 3, GREEN); G.text(1150, 380, "resolución", 3, 22, 'b', MUTE)
    G.text(700, 460, "NBD (día laborable siguiente) · 4 horas", 3, 22, 'b', BLUE)
    G.box(30, 510, 600, 100, "Keep your drive", 4, AMBL, size=28)
    G.box(650, 510, 600, 100, "ENS del proveedor · encargado RGPD", 5, BLUEL, size=24)
    G.box(870, 200, 380, 120, "", 2, CARD)
    G.text(1060, 260, "cobertura", 2, 28, 'x', MUTE)

def m_itil(G):
    G.box(30, 30, 280, 120, "ITIL v1", 0, GREY, size=28, sub="CCTA · 1989", subsize=20)
    G.box(30, 180, 280, 120, "ITIL v2", 1, BLUEL, size=28, sub="2000 · soporte + provisión", subsize=18)
    G.box(30, 330, 280, 120, "ITIL v3", 2, AMBL, size=28, sub="2007/2011 · 26 procesos", subsize=18)
    G.box(30, 480, 280, 120, "ITIL 4", 3, NAVY, '#FFFFFF', size=30, sub="2019 · 34 prácticas", subsize=18)
    G.line([(170, 150), (170, 180)], 1, LINE); G.line([(170, 300), (170, 330)], 2, LINE); G.line([(170, 450), (170, 480)], 3, LINE)
    names = ["Estrategia", "Diseño", "Transición", "Operación", "Mejora continua"]
    for i, t in enumerate(names):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        G.box(700 + 200 * math.cos(a) - 105, 200 + 150 * math.sin(a) - 35, 210, 70, t, 2, AMBL if t == "Operación" else CARD, size=22)
    G.text(700, 200, "ciclo de vida", 2, 22, 'b', MUTE)
    acts = ["Planificar", "Mejorar", "Involucrar", "Diseñar y transición", "Obtener / construir", "Entregar y soporte"]
    for i, t in enumerate(acts):
        G.box(380 + (i % 3) * 300, 430 + (i // 3) * 95, 285, 80, t, 4, GREENL, size=21)
    G.text(1100, 400, "cadena de valor", 4, 22, 'b', GREEN)
    G.box(980, 30, 280, 110, "PeopleCert", 0, CARD, size=26, sub="compró AXELOS 2021", subsize=18)

def m_principios(G):
    pr = ["Centrarse en el valor", "Comenzar donde se está", "Iterar con retroalimentación", "Colaborar y visibilidad", "Holístico", "Simple y práctico", "Optimizar y automatizar"]
    for i, t in enumerate(pr):
        g = 1 if i < 3 else 2
        G.box(30 + (i % 4) * 310, 30 + (i // 4) * 120, 295, 100, f"{i+1}. {t}", g, BLUEL if g == 1 else GREENL, size=23)
    G.box(30, 300, 620, 170, "ISO/IEC 20000-1:2018", 3, NAVY, '#FFFFFF', size=32, sub="SGS certificable · de BS 15000", subsize=22)
    for i, t in enumerate(["COBIT", "MOF", "FitSM", "VeriSM", "SIAM"]):
        G.box(680 + (i % 3) * 195, 300 + (i // 3) * 95, 180, 80, t, 4, CARD, size=24)

def m_incprob(G):
    for i in range(3):
        G.box(30, 40 + i * 130, 300, 100, f"Incidencia {i+1}", 1, REDL, size=26)
        G.arrow(335, 90 + i * 130, 455, 220, 2)
    G.box(460, 160, 300, 120, "Problema", 2, AMBL, size=32, sub="causa desconocida", subsize=20)
    G.arrow(765, 220, 885, 220, 4, label="causa hallada")
    G.box(890, 160, 360, 120, "Error conocido", 4, BLUEL, size=30, sub="KEDB · aún sin resolver", subsize=20)
    G.box(30, 460, 560, 140, "Gestión de incidencias", 3, GREENL, size=28, sub="restablecer cuanto antes", subsize=22)
    G.box(620, 460, 630, 140, "Gestión de problemas", 3, AMBL, size=28, sub="eliminar la causa raíz", subsize=22)
    G.box(890, 310, 360, 110, "Workaround", 5, CARD, size=28, sub="solución provisional", subsize=20)

def m_peticion(G):
    tiles = [("Petición de servicio", "algo normal, sin fallo\nalta · contraseña · software", 1, GREENL), ("Evento", "cambio de estado relevante\ninformativo · advertencia · excepción", 2, BLUEL),
             ("Incidencia mayor", "impacto muy alto\ngestor dedicado · revisión posterior", 3, REDL), ("Incidente de seguridad", "perjudica la seguridad\nprocedimiento propio", 4, AMBL)]
    for i, (t, s, g, f) in enumerate(tiles):
        G.box(30 + (i % 2) * 630, 40 + (i // 2) * 300, 600, 270, t, g, f, size=34, sub=s, subsize=24)

def m_fases(G):
    st = ["Registro", "Categorización", "Priorización", "Diagnóstico inicial", "Escalado", "Investigación", "Resolución", "Cierre"]
    gs = [1, 2, 2, 3, 4, 4, 5, 5]
    for i, t in enumerate(st):
        x = 30 + (i % 4) * 310; y = 60 + (i // 4) * 230
        G.box(x, y, 280, 140, f"{i+1}. {t}", gs[i], AMBL if t == "Escalado" else (GREENL if t == "Cierre" else BLUEL), size=25)
        if i % 4 < 3: G.arrow(x + 283, y + 70, x + 308, y + 70, gs[i + 1])
    G.line([(1180, 200), (1180, 245), (170, 245), (170, 285)], 4, MUTE, 4)
    G.text(1200, 230, "FCR", 3, 22, 'x', BLUE, 'lm')
    G.box(30, 540, 1220, 80, "El service desk conserva la propiedad y comunica hasta el cierre", 6, NAVY, '#FFFFFF', size=26)

def m_matriz(G):
    G.text(120, 30, "", 0)
    labs = ["Alta", "Media", "Baja"]
    pr = [[1, 2, 3], [2, 3, 4], [3, 4, 5]]
    col = {1: '#E7A39C', 2: REDL, 3: AMBL, 4: BLUEL, 5: GREENL}
    G.text(480, 25, "URGENCIA (rapidez)", 2, 26, 'x', BLUE)
    G.text(130, 595, "↑ IMPACTO", 1, 26, 'x', BLUE)
    for j, l in enumerate(labs):
        G.text(260 + j * 220, 75, l, 2, 24, 'b', MUTE)
        G.text(130, 170 + j * 150, l, 1, 24, 'b', MUTE)
    for i in range(3):
        for j in range(3):
            p = pr[i][j]
            G.box(160 + j * 220, 110 + i * 150, 200, 130, f"P{p}", 3, col[p], size=40)
    G.box(880, 110, 380, 170, "P1 crítica", 4, '#E7A39C', size=32, sub="respuesta 15 min · resolución 4 h", subsize=20)
    G.box(880, 310, 380, 130, "P5 planificable", 4, GREENL, size=28)
    G.text(1070, 500, "tiempos según el ANS", 4, 24, 'b', MUTE)

def m_escalado(G):
    for i, (t, f) in enumerate([("Nivel 1", BLUEL), ("Nivel 2", BLUEL), ("Nivel 3", BLUEL)]):
        G.box(40 + i * 300, 420, 240, 130, t, 1, f, size=30)
        if i < 2: G.arrow(285 + i * 300, 485, 335 + i * 300, 485, 1)
    G.text(410, 590, "funcional (horizontal): más conocimiento", 1, 24, 'x', BLUE)
    for i, t in enumerate(["Técnico", "Responsable", "Dirección"]):
        G.box(1000, 420 - i * 170, 260, 130, t, 2, AMBL, size=28)
        if i < 2: G.arrow(1130, 415 - i * 170, 1130, 385 - i * 170 - 0, 2)
    G.text(1130, 30, "jerárquico (vertical)", 2, 24, 'x', '#9A6512')
    G.box(40, 60, 820, 230, "Modelos de incidencia", 3, GREENL, size=32, sub="pasos · responsables · plazos · escalados predefinidos", subsize=24)

def m_desk(G):
    tiles = [("Local", 1), ("Centralizado", 2), ("Virtual", 3), ("Follow the sun", 4)]
    for i, (t, g) in enumerate(tiles):
        x = 30 + (i % 2) * 630; y = 30 + (i // 2) * 300
        G.rect(x, y, 600, 270, g, '#EEF3F8', 18); G.text(x + 300, y + 35, t, g, 30, 'x')
    G.box(80, 120, 160, 90, "Desk", 1, NAVY, '#FFFFFF', size=24)
    for k in range(3): G.circle(330 + k * 90, 165, 32, "U", 1, BLUEL, size=20)
    G.box(870, 120, 160, 90, "Desk", 2, NAVY, '#FFFFFF', size=24)
    for k in range(3):
        G.box(1090, 80 + k * 65, 130, 55, f"Sede {k+1}", 2, BLUEL, size=18); G.arrow(1085, 107 + k * 65, 1035, 165, 2)
    for k in range(3):
        G.circle(110 + k * 140, 430, 40, "📍" if False else "Ag.", 3, BLUEL, size=20)
    G.rect(70, 500, 410, 60, 3, AMBL, 10); G.text(275, 530, "un único centro para el usuario", 3, 20, 'b')
    for k, h in enumerate(["Madrid", "Manila", "México"]):
        a = -math.pi / 2 + k * 2 * math.pi / 3
        G.circle(960 + 140 * math.cos(a), 510 + 60 * math.sin(a), 40, h, 4, GREENL, size=18)
    G.text(960, 510, "24 h", 4, 26, 'x', GREEN)

def m_niveles_sop(G):
    lv = [("N0", "autoservicio · portal · chatbot", 1, GREENL), ("N1", "service desk · lo sencillo", 2, BLUEL), ("N2", "especialistas · in situ", 3, AMBL), ("N3", "expertos · desarrollo · fabricante", 4, REDL)]
    for i, (n, s, g, f) in enumerate(lv):
        w = 600 + i * 160
        G.box(640 - w / 2, 470 - i * 130, w, 110, f"{n} · {s}", g, f, size=28)
    G.arrow(1200, 90, 1200, 520, 5); G.text(1150, 60, "shift-left", 5, 26, 'x', GREEN)
    G.text(1060, 560, "más barato y rápido", 5, 20, 'b', MUTE)

def m_tools(G):
    for i, t in enumerate(["Teléfono ACD/IVR", "Correo", "Portal", "Chat", "Presencial"]):
        G.box(20 + i * 252, 30, 236, 80, t, 1, CARD, size=22)
        G.arrow(138 + i * 252, 115, 640, 200, 1, head=12)
    G.box(390, 210, 500, 110, "Herramienta ITSM", 2, NAVY, '#FFFFFF', size=32)
    for i, t in enumerate(["ServiceNow", "BMC Helix", "Jira SM", "Ivanti"]):
        G.box(20 + i * 150, 360, 140, 70, t, 2, BLUEL, size=19)
    for i, t in enumerate(["GLPI", "OTRS/Znuny", "iTop", "osTicket"]):
        G.box(680 + i * 150, 360, 140, 70, t, 3, GREENL, size=19)
    G.text(330, 455, "comerciales", 2, 20, 'b', MUTE); G.text(980, 455, "libres (GLPI, muy usado en la AGE)", 3, 20, 'b', GREEN)
    G.box(20, 500, 820, 110, "Tiques · flujos · catálogo · CMDB · ANS · monitorización", 4, AMBL, size=24)
    G.box(860, 500, 400, 110, "Control remoto", 5, CARD, size=26, sub="TeamViewer · AnyDesk", subsize=19)

def m_ans(G):
    G.box(30, 40, 300, 130, "Cliente", 2, GREY, size=30)
    G.box(500, 40, 300, 130, "Proveedor TI", 2, NAVY, '#FFFFFF', size=28)
    G.arrow(335, 105, 495, 105, 2, both=True, label="SLA / ANS")
    G.box(400, 330, 240, 110, "Grupo redes", 3, BLUEL, size=24); G.box(680, 330, 240, 110, "Grupo sistemas", 3, BLUEL, size=24)
    G.arrow(650, 175, 520, 325, 3); G.arrow(650, 175, 800, 325, 3); G.text(470, 260, "OLA (interno)", 3, 22, 'x', BLUE)
    G.box(980, 40, 280, 130, "Proveedor externo", 4, AMBL, size=26)
    G.arrow(805, 105, 975, 105, 4, both=True, label="UC")
    G.box(30, 490, 1230, 120, "KPI: MTTR · % en plazo · FCR · reabiertas · backlog · CSAT · XLA", 1, CARD, size=26)

def m_problemas(G):
    G.box(30, 30, 380, 110, "Identificación", 2, BLUEL, size=28)
    G.box(450, 30, 380, 110, "Control del problema", 2, AMBL, size=26, sub="causa raíz · workaround", subsize=19)
    G.box(870, 30, 380, 110, "Control de errores", 2, GREENL, size=26, sub="→ solicitud de cambio", subsize=19)
    G.arrow(415, 85, 445, 85, 2); G.arrow(835, 85, 865, 85, 2)
    G.text(220, 175, "reactiva + proactiva", 1, 22, 'b', MUTE)
    # espina de pescado
    G.line([(80, 410), (900, 410)], 3, INK, 5)
    G.box(910, 360, 330, 100, "Problema", 3, REDL, size=30)
    for i, t in enumerate(["Personas", "Procesos", "Tecnología", "Proveedores"]):
        x = 200 + (i % 2) * 360; up = i < 2
        G.line([(x, 260 if up else 560), (x + 140, 410)], 3, MUTE, 4)
        G.text(x, 240 if up else 585, t, 3, 22, 'b', INK)
    G.text(490, 620, "Ishikawa", 3, 22, 'x', BLUE)
    G.box(1000, 500, 260, 120, "5 porqués · Pareto · Kepner-Tregoe", 3, CARD, size=20)
    G.box(1000, 190, 260, 140, "Cambios · CFIA · árbol de fallos · post-mortem", 4, CARD, size=20)

def m_normativa(G):
    G.box(30, 30, 600, 170, "ENS", 1, NAVY, '#FFFFFF', size=40, sub="art. 25 · op.exp.7 · op.exp.9 → CCN-CERT", subsize=22)
    G.box(660, 30, 600, 170, "Guía Nacional", 2, BLUEL, size=32, sub="bajo · medio · alto · muy alto · crítico", subsize=22)
    for i, (t, s) in enumerate([("CCN-CERT", "sector público"), ("INCIBE-CERT", "ciudadanos y empresas"), ("ESPDEF-CERT", "defensa")]):
        G.box(30 + i * 415, 230, 400, 110, t, 3, AMBL, size=28, sub=s, subsize=20)
    G.line([(60, 470), (1220, 470)], 4, INK, 4)
    for x, t, s in [(80, "0", "incidente"), (330, "24 h", "alerta temprana"), (640, "72 h", "notificación"), (1180, "1 mes", "informe final")]:
        G.circle(x, 470, 16, '', 4, AMBER); G.text(x, 420, t, 4, 28, 'x'); G.text(x, 515, s, 4, 20, 'b', MUTE)
    G.text(640, 380, "NIS2", 4, 26, 'x', BLUE)
    G.box(330, 560, 620, 70, "RGPD: AEPD en 72 h (art. 33)", 5, REDL, size=26)

def m_respuesta(G):
    st = [("Preparación", 1, GREY), ("Detección y análisis", 2, BLUEL), ("Contención", 3, AMBL), ("Erradicación", 4, REDL), ("Recuperación", 5, GREENL), ("Lecciones aprendidas", 5, CARD)]
    cx, cy, R = 640, 310, 230
    for i, (t, g, f) in enumerate(st):
        a = -math.pi / 2 + i * 2 * math.pi / 6
        G.box(cx + R * 1.6 * math.cos(a) - 150, cy + R * math.sin(a) - 50, 300, 100, t, g, f, size=24)
    G.text(cx, cy - 20, "CCN-STIC 817", 1, 28, 'x', BLUE); G.text(cx, cy + 20, "NIST SP 800-61", 1, 24, 'b', MUTE)

def m_ccn(G):
    tools = [("LUCIA", "notificar incidentes", 1, NAVY), ("REYES", "amenazas · MISP", 2, BLUEL), ("PILAR", "riesgos · MAGERIT", 3, AMBL),
             ("MARTA", "análisis de malware", 3, AMBL), ("microCLAUDIA", "ransomware", 3, AMBL), ("SAT", "alerta temprana · Red SARA", 4, GREENL)]
    for i, (t, s, g, f) in enumerate(tools):
        G.box(30 + (i % 3) * 420, 60 + (i // 3) * 280, 390, 240, t, g, f, '#FFFFFF' if f == NAVY else INK, size=36, sub=s, subsize=24)

def m_copia_arch(G):
    G.box(30, 40, 380, 140, "Producción", 0, GREY, size=30)
    G.box(870, 30, 380, 160, "Copia", 1, GREENL, size=32, sub="versiones: lun · mar · mié…", subsize=20)
    G.arrow(415, 90, 865, 90, 1, label="copia")
    G.box(870, 230, 380, 140, "Archivo", 2, AMBL, size=32, sub="se borra de producción", subsize=20)
    G.arrow(415, 140, 865, 290, 2, label="mover históricos")
    G.box(30, 400, 380, 140, "Réplica / RAID", 3, BLUEL, size=30)
    G.arrow(220, 185, 220, 395, 3, both=True)
    G.text(600, 450, "borrado o ransomware se replica también", 3, 22, 'b', RED)
    G.box(450, 520, 800, 100, "La replicación NO sustituye a la copia", 4, REDL, size=30)

def m_rpo(G):
    G.line([(30, 200), (1250, 200)], 0, INK, 5)
    G.circle(230, 200, 16, '', 1, BLUE); G.text(230, 140, "última copia", 1, 22, 'b', BLUE)
    G.circle(480, 200, 22, '', 0, RED); G.text(480, 140, "desastre", 0, 26, 'x', RED)
    G.circle(830, 200, 16, '', 2, GREEN); G.text(830, 140, "sistema recuperado", 2, 22, 'b', GREEN)
    G.circle(1050, 200, 16, '', 3, NAVY); G.text(1050, 140, "trabajo reanudado", 3, 22, 'b', INK)
    G.rect(230, 230, 250, 55, 1, REDL, 8); G.text(355, 257, "RPO → frecuencia", 1, 22, 'x', RED)
    G.rect(480, 230, 350, 55, 2, AMBL, 8); G.text(655, 257, "RTO → tecnología", 2, 22, 'x', '#9A6512')
    G.rect(830, 230, 220, 55, 3, BLUEL, 8); G.text(940, 257, "WRT", 3, 22, 'x', BLUE)
    G.rect(480, 300, 700, 55, 3, GREY, 8); G.text(830, 327, "MTD (máximo tolerable, BIA)", 3, 22, 'x')
    G.box(250, 400, 780, 100, "RTO + WRT ≤ MTD", 4, NAVY, '#FFFFFF', size=40)
    G.box(250, 530, 780, 90, "RPO 10 min · RTO 2 h", 5, GREENL, size=28)

def m_incr(G):
    days = ["Dom", "Lun", "Mar", "Mié", "Jue"]
    for i, d in enumerate(days): G.text(330 + i * 200, 30, d, 0, 26, 'x', MUTE)
    G.text(130, 110, "Completa", 1, 26, 'x'); G.text(130, 230, "Incremental", 2, 26, 'x'); G.text(130, 350, "Diferencial", 3, 26, 'x')
    for i in range(4):
        G.box(260 + i * 200, 70, 150, 80, "TODO", 1, NAVY, '#FFFFFF', size=20)
    G.box(260, 190, 150, 80, "COMPLETA", 2, NAVY, '#FFFFFF', size=18); G.box(260, 310, 150, 80, "COMPLETA", 3, NAVY, '#FFFFFF', size=18)
    for i in range(1, 4):
        G.rect(260 + i * 200, 210, 60, 40, 2, BLUEL, 6)
        G.rect(260 + i * 200, 350 - 15 * i, 50 + 25 * i, 30 * i, 3, AMBL, 6)
    G.text(1080, 230, "borra bit", 2, 20, 'b', MUTE); G.text(1080, 350, "NO borra bit", 3, 20, 'b', RED)
    G.box(30, 470, 600, 150, "Fallo el jueves · incremental", 4, BLUEL, size=26, sub="dom + lun + mar + mié = 4 copias", subsize=24)
    G.box(660, 470, 600, 150, "Fallo el jueves · diferencial", 4, AMBL, size=26, sub="dom + mié = 2 copias", subsize=24)

def m_otros(G):
    tiles = [("Completa sintética", "completa + incrementales en el servidor\n(incremental permanente / inversa)", 1, BLUEL), ("Espejo", "sin versiones: replica los borrados", 2, REDL),
             ("CDP", "captura continua · RPO ≈ 0", 3, GREENL), ("Instantánea", "copy-on-write · rápida\nNO es copia: depende del original", 4, AMBL)]
    for i, (t, s, g, f) in enumerate(tiles):
        G.box(30 + (i % 2) * 630, 20 + (i // 2) * 210, 600, 190, t, g, f, size=32, sub=s, subsize=22)
    for i, t in enumerate(["Fichero", "Imagen · bare-metal", "Aplicación", "VM · CBT"]):
        G.box(30 + i * 310, 460, 290, 150, t, 5, CARD, size=26)

def m_coher(G):
    G.box(30, 60, 580, 380, "Crash-consistent", 1, REDL, size=34, sub="como un apagado de golpe\nbúferes sin vaciar", subsize=24)
    G.box(670, 60, 580, 380, "Application-consistent", 2, GREENL, size=32, sub="VSS: congela escrituras\ny vacía búferes · copia en caliente de BD", subsize=24)

def m_soportes(G):
    G.box(30, 30, 400, 280, "Cinta LTO", 1, NAVY, '#FFFFFF', size=36, sub="LTO-9: 18 TB · LTO-10 ≈ 30 TB\nWORM · cifrado", subsize=22)
    G.box(30, 330, 400, 110, "barata · +30 años · air gap", 2, GREENL, size=22)
    G.box(30, 455, 400, 90, "lenta · secuencial", 2, REDL, size=22)
    G.box(450, 30, 400, 280, "Disco", 3, BLUEL, size=36, sub="rápido · deduplicación\nData Domain · StoreOnce · VTL", subsize=22)
    G.box(450, 330, 400, 110, "D2D2T: disco → disco → cinta", 3, CARD, size=22)
    G.box(870, 30, 380, 280, "Nube (BaaS)", 4, AMBL, size=34, sub="S3 Object Lock\nancho de banda · salida · soberanía", subsize=22)
    G.box(870, 330, 380, 110, "CCN-STIC 823", 4, CARD, size=24)
    G.box(450, 470, 800, 140, "Rotación GFS: hijo diario · padre semanal · abuelo mensual", 5, CARD, size=24, sub="y torre de Hanói", subsize=20)

def m_dedup(G):
    cols = [AMBL, BLUEL, GREENL, REDL]
    seq = [0, 1, 2, 0, 1, 3, 0, 2]
    for i, c in enumerate(seq):
        G.box(30 + i * 75, 60, 65, 65, "", 1, cols[c], r=6)
    G.text(330, 30, "datos con bloques repetidos", 1, 20, 'b', MUTE)
    G.arrow(640, 92, 720, 92, 1, label="hash")
    for i in range(4): G.box(740 + i * 80, 60, 65, 65, "", 1, cols[i], r=6)
    G.text(1180, 92, "10:1 a 50:1", 1, 26, 'x', GREEN)
    G.box(30, 170, 600, 100, "Origen (menos red) o destino", 2, CARD, size=24)
    G.box(660, 170, 600, 100, "1. deduplicar · 2. comprimir · 3. cifrar", 3, AMBL, size=24)
    G.box(30, 310, 600, 140, "Inmutable", 4, NAVY, '#FFFFFF', size=34, sub="WORM · hardened repo · Object Lock", subsize=20)
    G.box(660, 310, 600, 140, "Desconectada", 4, GREENL, size=32, sub="air gap · cyber vault", subsize=20)
    G.box(30, 490, 1230, 120, "Infraestructura aislada · MFA · cuatro ojos · detección de anomalías · restauración limpia", 5, BLUEL, size=24)

def m_politica(G):
    qs = ["¿Qué?", "¿Cuándo? (RPO)", "¿Tipo?", "¿Dónde?", "¿Retención?", "¿Quién?"]
    for i, t in enumerate(qs):
        G.box(30 + i * 207, 30, 195, 90, t, 1, BLUEL, size=22)
    G.box(30, 160, 600, 140, "Pruebas de restauración", 2, REDL, size=30, sub="periódicas · miden el RTO real · SureBackup", subsize=20)
    G.box(660, 160, 600, 140, "Custodia", 3, AMBL, size=30, sub="fuera de las instalaciones · transporte seguro", subsize=20)
    G.box(30, 340, 600, 140, "Cifrado", 4, GREENL, size=30, sub="claves custodiadas aparte", subsize=20)
    G.box(660, 340, 600, 140, "SaaS (M365)", 5, CARD, size=30, sub="responsabilidad compartida · OneDrive NO es copia", subsize=20)
    G.text(640, 560, "una copia no probada no garantiza nada", 2, 30, 'x', RED)

def m_software(G):
    G.box(450, 30, 380, 120, "Servidor de copias", 3, NAVY, '#FFFFFF', size=28, sub="planificación · catálogo", subsize=18)
    G.box(30, 220, 300, 110, "Agentes / hipervisor", 3, CARD, size=24)
    G.box(490, 220, 300, 110, "Servidor de medios", 3, BLUEL, size=24)
    G.box(950, 220, 300, 110, "Repositorio", 3, GREENL, size=26)
    G.arrow(335, 275, 485, 275, 3); G.arrow(795, 275, 945, 275, 3); G.arrow(640, 155, 640, 215, 3)
    for i, t in enumerate(["Veeam", "Commvault", "NetBackup", "Storage Protect", "Rubrik", "Cohesity"]):
        G.box(30 + i * 207, 380, 195, 80, t, 1 if i < 4 else 2, AMBL, size=22)
    for i, t in enumerate(["Bacula", "Bareos", "rsync", "Borg", "Restic"]):
        G.box(30 + i * 250, 480, 230, 60, t, 2, CARD, size=20)
    G.box(30, 560, 1230, 60, "ENS mp.info.6 · op.cont · mp.si", 4, NAVY, '#FFFFFF', size=24)

def m_bcp(G):
    G.rect(30, 30, 1220, 420, 2, '#EEF3F8', 20); G.text(640, 65, "BCP · continuidad del negocio (personas, procesos, locales, proveedores)", 2, 24, 'x', BLUE)
    G.box(380, 110, 520, 150, "DRP", 1, NAVY, '#FFFFFF', size=38, sub="recuperar los sistemas de TI", subsize=22)
    G.box(80, 300, 520, 120, "BIA", 3, AMBL, size=34, sub="procesos críticos → MTD, RTO, RPO", subsize=20)
    G.box(680, 300, 520, 120, "ISO 22301 · ISO/IEC 27031", 4, CARD, size=24, sub="ROL / MBCO", subsize=20)
    for i, t in enumerate(["op.cont.1 BIA", "op.cont.2 plan", "op.cont.3 pruebas", "op.cont.4 medios alt."]):
        G.box(30 + i * 310, 490, 295, 100, t, 5, GREENL, size=22)

def m_centros(G):
    cs = [("Frío", "sin equipos", "días/semanas", 1, BLUEL), ("Templado", "parte de equipos", "horas/días", 2, AMBL), ("Caliente", "réplica operativa", "minutos/horas", 3, REDL), ("Activo-activo", "ambos en producción", "≈ 0", 4, '#E7A39C')]
    for i, (t, s, r, g, f) in enumerate(cs):
        h = 140 + i * 90
        G.box(30 + i * 310, 470 - h, 290, h, t, g, f, size=30, sub=s, subsize=20)
        G.text(175 + i * 310, 500, "RTO " + r, g, 22, 'x', INK)
    G.arrow(30, 560, 1250, 560, 4, label="coste ↑")
    G.box(30, 590, 1220, 50, "", 0, '#EEF2F4', edge='#EEF2F4')
    G.box(880, 20, 370, 90, "DRaaS · móvil · recíprocos", 5, GREENL, size=22)

def m_pruebas(G):
    st = ["Lista de comprobación", "Simulacro de mesa", "Simulación", "En paralelo", "Interrupción completa"]
    for i, t in enumerate(st):
        x = 30 + i * 250; h = 120 + i * 80
        G.box(x, 520 - h, 230, h, t, i + 1, [GREY, BLUEL, BLUEL, AMBL, REDL][i], size=23)
    G.text(640, 580, "más realista → más arriesgada", 5, 26, 'x', RED)

DIAG = {
 'Qué es el mantenimiento': m_ambito, 'Fiabilidad, mantenibilidad y disponibilidad': m_fiab, 'Los nueves de la disponibilidad': m_nueves,
 'Sistemas en serie y en paralelo': m_serie, 'La curva de la bañera': m_banera, 'Correctivo y preventivo': m_tipos, 'Mantenimiento predictivo': m_predictivo,
 'Otros tipos y niveles': m_niveles, 'TPM, RCM y estrategia': m_tpm, 'Puestos de usuario': m_puesto, 'Servidores y gestión fuera de banda': m_bmc,
 'Red, impresión e inventario': m_inventario, 'Retirada de equipos': m_retirada, 'Alimentación eléctrica': m_energia, 'Climatización': m_clima,
 'Protección contra incendios': m_incendios, 'Seguridad física, DCIM y PUE': m_pue, 'Modalidades y contratos de soporte': m_contrato,
 'El marco ITIL': m_itil, 'Principios de ITIL 4 e ISO 20000': m_principios, 'Incidencia, problema y error conocido': m_incprob,
 'Petición, evento e incidencia mayor': m_peticion, 'Fases de la gestión de incidencias': m_fases, 'Impacto, urgencia y prioridad': m_matriz,
 'Escalado funcional y jerárquico': m_escalado, 'El centro de servicio': m_desk, 'Niveles de soporte': m_niveles_sop, 'Herramientas y canales': m_tools,
 'Indicadores y ANS': m_ans, 'Gestión de problemas': m_problemas, 'Incidentes de seguridad: normativa': m_normativa,
 'Fases de la respuesta a incidentes': m_respuesta, 'Herramientas del CCN-CERT': m_ccn, 'Copia, archivo y replicación': m_copia_arch,
 'RPO, RTO, MTD y WRT': m_rpo, 'Completa, incremental y diferencial': m_incr, 'Sintética, CDP, espejo e instantáneas': m_otros,
 'Coherencia de las copias': m_coher, 'Cintas, discos y nube': m_soportes, 'Deduplicación y ransomware': m_dedup, 'Política, pruebas y custodia': m_politica,
 'Software de copias y ENS': m_software, 'DRP, BCP y BIA': m_bcp, 'Centros de respaldo': m_centros, 'Pruebas del plan': m_pruebas,
}
