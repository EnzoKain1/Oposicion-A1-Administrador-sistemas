# Esquemas del tema IV.5
from diag import G, fnt, INK, MUTE, LINE, CARD, AMBER, BLUE, BLUEL, GREEN, GREENL, RED, REDL, AMBL, GREY, NAVY
import math
PAR = '#F6C67A'; DAT = '#CFE0F7'; MIR = '#BFE3CC'

def disk(G, x, y, w, h, cells, g, label=None, dead=False):
    """dibuja un disco (columna) con celdas [(texto, color)]"""
    G.rect(x, y, w, h, g, '#DDE4EA' if not dead else REDL, 12)
    ch = (h - 20) / max(1, len(cells))
    for i, (t, c) in enumerate(cells):
        G.box(x + 8, y + 10 + i * ch, w - 16, ch - 8, t, g, c, size=20, r=6)
    if label: G.text(x + w / 2, y + h + 22, label, g, 20, 'b', RED if dead else MUTE)

def a_jer(G):
    lv = [("Registros · cachés", 1, '#E7A39C'), ("RAM · memoria persistente", 1, REDL), ("SSD NVMe", 2, AMBL), ("SSD SATA / SAS", 2, AMBL), ("HDD", 2, BLUEL), ("Cinta · archivo en nube", 3, GREENL)]
    for i, (t, g, f) in enumerate(lv):
        w = 260 + i * 110
        G.box(400 - w / 2, 20 + i * 92, w, 80, t, g, f, size=24)
    G.arrow(780, 30, 780, 560, 1); G.text(800, 40, "más rápido y caro", 1, 20, 'b', RED, 'lm'); G.text(800, 550, "más capacidad y barato", 1, 20, 'b', GREEN, 'lm')
    G.box(940, 60, 320, 160, "1 TB = 10¹²", 4, CARD, size=30, sub="1 TiB = 2⁴⁰ bytes", subsize=24)
    for i, (t, w) in enumerate([("bruta", 320), ("utilizable", 240), ("efectiva", 300)]):
        G.rect(940, 290 + i * 90, w, 60, 5, [GREY, BLUEL, GREENL][i], 8); G.text(950, 320 + i * 90, t, 5, 22, 'x', INK, 'lm')

def a_iops(G):
    G.text(320, 30, "Aleatorio · bloques pequeños", 1, 24, 'x')
    import random
    pos = [3, 17, 8, 22, 1, 13, 26, 6, 19, 11]
    for i in range(28): G.rect(40 + i * 20, 70, 16, 60, 1, GREY, 3)
    for p in pos: G.rect(40 + p * 20, 70, 16, 60, 1, '#8DB4E8', 3)
    G.box(40, 160, 560, 100, "IOPS", 1, BLUEL, size=40, sub="BD OLTP · virtualización", subsize=20)
    G.text(960, 30, "Secuencial · bloques grandes", 2, 24, 'x')
    for i in range(28): G.rect(680 + i * 20, 70, 16, 60, 2, AMBL if 4 <= i < 24 else GREY, 3)
    G.box(680, 160, 560, 100, "Throughput (MB/s)", 2, AMBL, size=34, sub="copias · vídeo · análisis", subsize=20)
    G.box(40, 310, 1200, 100, "Latencia: ms o µs por operación", 3, GREENL, size=30)
    for i, t in enumerate(["bloque", "lect./escr.", "aleatorio/secuencial", "cola"]):
        G.box(40 + i * 305, 460, 285, 90, t, 4, CARD, size=24)

def a_hdd(G):
    G.circle(260, 300, 220, '', 0, '#DDE4EA')
    for r in (190, 140, 90): G.circle(260, 300, r, '', 0, '#DDE4EA', edge='#B9C6CF')
    G.circle(260, 300, 40, '', 0, NAVY)
    G.line([(520, 520), (390, 180)], 1, INK, 10); G.circle(390, 180, 14, '', 1, AMBER)
    G.text(560, 330, "búsqueda", 1, 22, 'x', BLUE, 'lm')
    G.arrow(470, 300, 420, 140, 2, label=None); G.text(600, 120, "latencia rotacional", 2, 22, 'x', '#9A6512', 'lm')
    G.box(820, 30, 440, 160, "7.200 rpm ≈ 4,17 ms", 2, AMBL, size=28, sub="10.000 → 3 ms · 15.000 → 2 ms", subsize=22)
    G.box(820, 210, 440, 120, "75-200 IOPS · +30 TB", 3, BLUEL, size=28, sub="SMR · HAMR", subsize=20)
    G.box(820, 350, 210, 120, "SATA", 4, CARD, size=30, sub="6 Gbit/s", subsize=20)
    G.box(1050, 350, 210, 120, "SAS", 4, CARD, size=30, sub="12/24 · doble puerto", subsize=18)
    G.box(820, 490, 440, 100, "capacidad · datos fríos", 5, GREENL, size=26)

def a_ssd(G):
    G.box(30, 30, 560, 150, "µs · hasta +1 M IOPS", 1, GREENL, size=32)
    G.box(30, 200, 560, 110, "TBW · DWPD", 2, REDL, size=34, sub="resistencia limitada", subsize=20)
    names = ["SLC", "MLC", "TLC", "QLC"]
    for i, n in enumerate(names):
        x = 660 + i * 150
        G.box(x, 30, 130, 80, n, 3, NAVY, '#FFFFFF', size=28)
        for b in range(i + 1): G.rect(x + 10 + b * 28, 130, 22, 40, 3, AMBL, 4)
        G.rect(x + 20, 420 - (4 - i) * 50, 90, (4 - i) * 50, 3, GREENL, 6)
    G.text(960, 200, "bits por celda", 3, 20, 'b', MUTE); G.text(960, 450, "resistencia", 3, 20, 'b', GREEN)
    for i, t in enumerate(["wear leveling", "garbage collection", "over-provisioning", "TRIM"]):
        G.box(30 + i * 310, 490, 290, 90, t, 4, BLUEL, size=24)

def a_nvme(G):
    G.text(300, 30, "SATA / AHCI", 2, 26, 'x')
    G.rect(80, 70, 440, 40, 2, AMBL, 8); G.text(300, 90, "1 cola × 32 comandos", 2, 20, 'x')
    G.text(960, 30, "NVMe sobre PCIe", 1, 26, 'x', BLUE)
    for i in range(8): G.rect(700 + i * 65, 70, 50, 200, 1, BLUEL, 6)
    G.text(960, 300, "64K colas × 64K comandos", 2, 22, 'x', BLUE)
    for i, t in enumerate(["M.2", "U.2", "U.3", "E1.S", "E3.S"]):
        G.box(30 + i * 250, 350, 230, 70, t, 3, CARD, size=24)
    G.box(30, 450, 900, 120, "NVMe-oF: Fibre Channel · RDMA (RoCE) · TCP", 4, NAVY, '#FFFFFF', size=26)
    G.box(960, 450, 300, 120, "Optane · CXL", 5, GREY, size=26)

def a_tipos(G):
    G.text(210, 30, "Bloques", 1, 30, 'x')
    for i in range(12): G.box(40 + (i % 4) * 85, 70 + (i // 4) * 70, 75, 60, str(i), 1, BLUEL, size=18)
    G.text(210, 300, "LBA · LUN · SAN", 1, 22, 'b', MUTE)
    G.text(640, 30, "Ficheros", 2, 30, 'x')
    G.box(560, 70, 160, 50, "/", 2, AMBL, size=22, mono=True)
    for i, t in enumerate(["/docs", "/expedientes"]):
        G.box(460 + i * 200, 160, 180, 50, t, 2, AMBL, size=18, mono=True); G.line([(640, 120), (550 + i * 200, 160)], 2, MUTE, 2)
    G.box(470, 240, 160, 40, "a.pdf", 2, CARD, size=16, mono=True)
    G.text(640, 300, "NFS · SMB · NAS", 2, 22, 'b', MUTE)
    G.text(1070, 30, "Objetos", 3, 30, 'x')
    G.rect(900, 70, 340, 220, 3, '#EEF3F8', 20); G.text(1070, 90, "bucket", 3, 18, 'b', MUTE)
    for i in range(5):
        G.circle(950 + (i % 3) * 120, 150 + (i // 3) * 80, 30, "obj", 3, GREENL, size=16)
    G.box(900, 320, 340, 140, "datos + metadatos + ID", 4, GREENL, size=22, sub="API S3 · once nueves · erasure coding", subsize=18)
    G.box(30, 500, 1230, 90, "objetos: más latencia · se sustituyen completos · S3, Ceph, MinIO", 5, AMBL, size=24)

def a_das(G):
    for i in range(3):
        x = 60 + i * 420
        G.box(x, 60, 300, 140, f"Servidor {i+1}", 1, NAVY, '#FFFFFF', size=28)
        G.box(x + 30, 240, 240, 120, "discos", 1, BLUEL, size=26)
        G.line([(x + 150, 200), (x + 150, 240)], 1, INK, 4)
        G.rect(x + 30, 380, 240 * [0.9, 0.2, 0.5][i], 30, 2, AMBL, 6); G.rect(x + 30, 380, 240, 30, 2, None or GREY, 6) if False else None
    G.text(640, 450, "islas: la capacidad libre no se comparte", 2, 24, 'x', RED)
    G.box(30, 490, 600, 100, "Si cae el servidor, sus datos no están", 3, REDL, size=24)
    G.box(660, 490, 600, 100, "Base de HCI y SDS", 4, GREENL, size=26)

def a_nas(G):
    for i in range(3):
        G.box(30 + i * 230, 40, 200, 90, ["Linux", "Windows", "Mac"][i], 0, GREY, size=24)
        G.line([(130 + i * 230, 130), (130 + i * 230, 200)], 0, INK, 3)
    G.line([(80, 200), (640, 200)], 0, INK, 5); G.text(700, 200, "LAN", 0, 22, 'x', MUTE, 'lm')
    G.line([(360, 200), (360, 260)], 0, INK, 3)
    G.box(200, 260, 320, 140, "NAS", 0, NAVY, '#FFFFFF', size=40, sub="su propio sistema de ficheros", subsize=18)
    G.box(820, 30, 440, 160, "NFS (Sun, 1984)", 1, BLUEL, size=28, sub="/etc/exports · mount", subsize=20)
    G.box(820, 210, 440, 140, "v3 sin estado · v4 con estado", 2, BLUEL, size=24, sub="TCP 2049 · Kerberos · 4.1 pNFS", subsize=20)
    G.box(820, 370, 440, 100, "SMB · TCP 445 · CIFS", 3, AMBL, size=26)
    G.box(30, 440, 760, 130, "SMB 1 inseguro (WannaCry) · SMB 3: cifrado, multicanal, Direct", 4, REDL, size=22)
    G.box(820, 490, 440, 80, "Samba (Linux)", 5, GREENL, size=26)

def a_nas2(G):
    G.box(30, 30, 600, 140, "Ventajas", 1, GREENL, size=30, sub="sencillo · heterogéneo · Ethernet · centralizado", subsize=20)
    G.box(660, 30, 600, 140, "Inconvenientes", 2, REDL, size=30, sub="red · VLAN dedicada · scale-up", subsize=20)
    G.text(320, 220, "Scale-out NAS", 3, 26, 'x')
    for i in range(4): G.box(60 + i * 140, 260, 120, 120, f"nodo {i+1}", 3, BLUEL, size=20)
    G.rect(60, 395, 540, 40, 3, AMBL, 8); G.text(330, 415, "un único espacio de nombres", 3, 20, 'x')
    G.box(700, 240, 560, 160, "DFS", 4, CARD, size=34, sub="espacios de nombres · DFS-R", subsize=20)
    G.box(30, 470, 1230, 110, "NetApp ONTAP · PowerScale · Synology · QNAP · TrueNAS (ZFS)", 5, NAVY, '#FFFFFF', size=26)

def a_san(G):
    for i in range(3):
        G.box(40 + i * 300, 30, 250, 100, f"Servidor {i+1}", 4, NAVY, '#FFFFFF', size=24)
        G.box(90 + i * 300, 135, 150, 40, "HBA", 4, AMBL, size=18)
    G.line([(40, 160), (1240, 160)], 0, '#EEF2F4', 1)
    G.line([(60, 260), (900, 260)], 4, BLUE, 6); G.text(1000, 260, "fabric (FC)", 4, 22, 'x', BLUE)
    for i in range(3): G.line([(165 + i * 300, 175), (165 + i * 300, 260)], 4, BLUE, 4)
    G.box(250, 330, 420, 180, "Cabina", 4, BLUEL, size=32, sub="2 controladoras · caché · discos", subsize=20)
    G.line([(460, 260), (460, 330)], 4, BLUE, 4)
    for i, t in enumerate(["LUN 1", "LUN 2", "LUN 3"]): G.box(280 + i * 130, 440, 120, 50, t, 4, CARD, size=18)
    G.box(950, 30, 310, 120, "Rendimiento", 1, GREENL, size=26, sub="consolidación · HA · vMotion", subsize=18)
    G.box(950, 330, 310, 100, "LAN-free · boot from SAN", 2, GREENL, size=22)
    G.box(950, 450, 310, 100, "Coste · complejidad", 3, REDL, size=24)
    G.line([(30, 600), (1260, 600)], 0, LINE, 1)

def a_fc(G):
    G.box(30, 30, 600, 120, "Sin pérdidas", 1, BLUEL, size=30, sub="créditos buffer-to-buffer · FCP · FC-NVMe", subsize=20)
    sp = ["8", "16", "32", "64", "128"]
    for i, s in enumerate(sp): G.box(660 + i * 122, 30, 110, 120, s, 2, AMBL, size=30, sub="Gbit/s", subsize=16)
    G.text(210, 190, "punto a punto", 3, 22, 'b'); G.box(80, 210, 80, 60, "S", 3, GREY, size=20); G.box(260, 210, 80, 60, "A", 3, GREY, size=20); G.line([(160, 240), (260, 240)], 3, INK, 3)
    G.circle(560, 250, 60, "FC-AL", 3, REDL, size=20); G.text(560, 330, "≤ 126 · obsoleto", 3, 18, 'b', RED)
    G.box(780, 200, 200, 80, "Fabric A", 3, BLUEL, size=24); G.box(1020, 200, 200, 80, "Fabric B", 3, BLUEL, size=24)
    for i, t in enumerate(["FC-0 física", "FC-1 código", "FC-2 tramas", "FC-3 servicios", "FC-4 SCSI/NVMe"]):
        G.box(30 + i * 250, 370, 235, 70, t, 4, CARD, size=20)
    G.box(30, 470, 600, 110, "WWN 64 bits", 5, NAVY, '#FFFFFF', size=32, sub="WWNN nodo · WWPN puerto", subsize=20)
    G.box(660, 470, 600, 110, "FCID 24 bits", 5, GREENL, size=32, sub="lo asigna el switch en FLOGI", subsize=20)

def a_zone(G):
    G.box(30, 220, 200, 100, "Servidor", 1, NAVY, '#FFFFFF', size=24); G.text(250, 270, "N", 1, 26, 'x', BLUE)
    G.box(400, 200, 240, 140, "Switch 1", 1, GREY, size=26); G.text(380, 270, "F", 1, 26, 'x', BLUE)
    G.box(760, 200, 240, 140, "Switch 2", 1, GREY, size=26); G.text(700, 250, "E · ISL", 1, 22, 'x', BLUE)
    G.line([(230, 270), (400, 270)], 1, INK, 4); G.line([(640, 270), (760, 270)], 1, INK, 6)
    G.box(1080, 220, 180, 100, "Cabina", 1, BLUEL, size=24); G.line([(1000, 270), (1080, 270)], 1, INK, 4)
    G.box(30, 30, 380, 110, "NPIV", 2, AMBL, size=30, sub="varios WWPN en un puerto", subsize=18)
    G.rect(20, 190, 1250, 170, 3, None or '#FFF6E5', 20) if False else None
    G.box(450, 30, 810, 130, "Zoning (en el switch)", 3, GREENL, size=30, sub="quién habla con quién · seguridad y estabilidad", subsize=20)
    G.box(30, 400, 600, 110, "Hard (puerto) · Soft (WWN, habitual)", 4, CARD, size=24, sub="single initiator zoning", subsize=20)
    G.box(660, 400, 600, 180, "LUN masking (en la cabina)", 5, AMBL, size=28, sub="qué servidor (WWPN / IQN) ve qué LUN", subsize=20)

def a_mpio(G):
    G.box(450, 20, 380, 110, "Servidor", 0, NAVY, '#FFFFFF', size=30, sub="ve 1 dispositivo", subsize=18)
    G.box(470, 140, 150, 60, "HBA 1", 1, AMBL, size=20); G.box(660, 140, 150, 60, "HBA 2", 1, AMBL, size=20)
    G.box(250, 270, 260, 90, "Fabric A", 1, BLUEL, size=24); G.box(770, 270, 260, 90, "Fabric B", 1, BLUEL, size=24)
    G.box(250, 440, 260, 100, "Controladora A", 1, GREENL, size=22); G.box(770, 440, 260, 100, "Controladora B", 1, GREENL, size=22)
    for a, b in [((545, 200), (380, 270)), ((735, 200), (900, 270)), ((380, 360), (380, 440)), ((900, 360), (900, 440)), ((380, 360), (900, 440)), ((900, 360), (380, 440))]:
        G.line([a, b], 3, BLUE, 4)
    G.text(640, 580, "failover + reparto de carga · ALUA: rutas óptimas", 3, 22, 'x', BLUE)
    G.box(1060, 140, 210, 280, "MPIO · DM-Multipath · NMP · PowerPath", 4, CARD, size=20)

def a_iscsi(G):
    G.box(30, 40, 300, 140, "Iniciador", 0, NAVY, '#FFFFFF', size=30, sub="servidor", subsize=18)
    G.box(950, 40, 300, 140, "Destino", 0, BLUEL, size=30, sub="cabina", subsize=18)
    lay = [("Ethernet", GREY), ("IP", GREY), ("TCP 3260", AMBL), ("SCSI", BLUEL)]
    for i, (t, f) in enumerate(lay): G.box(430, 160 - i * 40, 420, 38, t, 1, f, size=20, r=6)
    G.arrow(335, 110, 425, 110, 1); G.arrow(855, 110, 945, 110, 1)
    G.text(640, 220, "IP SAN: barata · larga distancia", 1, 22, 'b', GREEN)
    G.box(30, 260, 600, 90, "Latencia TCP → TOE · HBA iSCSI · 10-100G", 2, REDL, size=22)
    G.box(30, 380, 1230, 90, "iqn.2024-01.es.ejemplo:almacen1", 3, CARD, size=28, mono=True)
    G.box(660, 260, 600, 90, "SendTargets · iSNS · CHAP · IPsec", 4, AMBL, size=22)
    G.box(30, 500, 1230, 90, "Red dedicada · jumbo frames MTU 9000 · multirruta", 5, GREENL, size=26)

def a_vs(G):
    G.box(30, 30, 600, 120, "FCoE", 1, GREY, size=34, sub="FC en Ethernet sin pérdidas (DCB) · en desuso", subsize=20)
    G.box(660, 30, 600, 120, "FCIP · NVMe/TCP", 2, CARD, size=30, sub="túnel entre SAN · en auge", subsize=20)
    rows = [("Acceso", "ficheros", "bloques"), ("Red", "LAN Ethernet", "dedicada"), ("Sistema de ficheros", "en el NAS", "en el servidor"), ("Protocolos", "NFS · SMB", "FC · iSCSI · NVMe-oF"), ("Uso", "compartir", "BD · virtualización")]
    G.box(300, 180, 470, 60, "NAS", 3, AMBL, size=28); G.box(790, 180, 470, 60, "SAN", 4, BLUEL, size=28)
    for i, (a, b, c) in enumerate(rows):
        y = 255 + i * 62
        G.box(30, y, 250, 54, a, 3, GREY, size=20); G.box(300, y, 470, 54, b, 3, CARD, size=22); G.box(790, y, 470, 54, c, 4, CARD, size=22)
    G.text(640, 590, "convergen en cabinas unificadas", 5, 22, 'x', GREEN)

# ---------- parte 2
def r_que(G):
    G.box(30, 40, 360, 140, "RAID", 0, NAVY, '#FFFFFF', size=44, sub="Berkeley 1988", subsize=20)
    for i in range(4): disk(G, 450 + i * 130, 30, 110, 250, [("", GREY)] * 3, 1)
    G.text(700, 310, "una unidad lógica", 1, 22, 'x')
    G.box(30, 360, 390, 130, "Striping", 2, BLUEL, size=30, sub="rendimiento en paralelo", subsize=20)
    G.box(445, 360, 390, 130, "Espejo / paridad", 3, GREENL, size=28, sub="reconstruir si falla", subsize=20)
    G.box(860, 360, 400, 130, "HW o SW", 4, AMBL, size=30, sub="controladora+BBU · mdadm · ZFS · LVM", subsize=18)

def r_01(G):
    G.text(300, 20, "RAID 0 · striping", 1, 28, 'x')
    disk(G, 80, 60, 200, 300, [("A1", DAT), ("A3", DAT), ("A5", DAT)], 1, "disco 1")
    disk(G, 320, 60, 200, 300, [("A2", DAT), ("A4", DAT), ("A6", DAT)], 2, "disco 2", dead=True)
    G.box(60, 420, 480, 150, "100 % · sin tolerancia", 2, REDL, size=28, sub="falla 1 → se pierde todo", subsize=22)
    G.text(960, 20, "RAID 1 · espejo", 3, 28, 'x')
    disk(G, 740, 60, 200, 300, [("A1", MIR), ("A2", MIR), ("A3", MIR)], 3, "disco 1")
    disk(G, 980, 60, 200, 300, [("A1", MIR), ("A2", MIR), ("A3", MIR)], 4, "disco 2", dead=True)
    G.box(720, 420, 480, 150, "50 % · tolera 1", 4, GREENL, size=28, sub="SO y logs · reconstrucción rápida", subsize=22)

def r_5(G):
    G.box(30, 20, 600, 90, "RAID 2-3: obsoletos (Hamming · byte)", 1, GREY, size=24)
    G.text(960, 40, "RAID 4: paridad dedicada → cuello de botella", 2, 22, 'x', RED)
    cells = [[("A1", DAT), ("B1", DAT), ("C1", DAT), ("Dp", PAR)], [("A2", DAT), ("B2", DAT), ("Cp", PAR), ("D1", DAT)], [("A3", DAT), ("Bp", PAR), ("C2", DAT), ("D2", DAT)], [("Ap", PAR), ("B3", DAT), ("C3", DAT), ("D3", DAT)]]
    for i in range(4): disk(G, 60 + i * 190, 140, 170, 330, cells[i], 3, f"disco {i+1}", dead=(i == 2))
    G.text(410, 520, "paridad XOR distribuida", 3, 22, 'x', '#9A6512')
    G.box(860, 140, 400, 110, "(n−1)/n · mín. 3", 3, AMBL, size=30)
    G.box(860, 270, 400, 110, "Penalización de escritura: 4", 4, REDL, size=24, sub="leer dato+paridad, escribir ambos", subsize=18)
    G.box(860, 400, 400, 170, "Reconstrucción larga", 5, REDL, size=26, sub="URE o 2º fallo = pérdida\nno con discos grandes", subsize=20)

def r_6(G):
    cells = [[("A1", DAT), ("B1", DAT), ("P", PAR), ("Q", '#E7A39C')], [("A2", DAT), ("P", PAR), ("Q", '#E7A39C'), ("D1", DAT)], [("P", PAR), ("Q", '#E7A39C'), ("C1", DAT), ("D2", DAT)], [("Q", '#E7A39C'), ("B2", DAT), ("C2", DAT), ("P", PAR)]]
    G.text(330, 15, "RAID 6 · doble paridad", 1, 26, 'x')
    for i in range(4): disk(G, 20 + i * 155, 50, 140, 250, cells[i], 1 if i < 2 else 2, None, dead=(i >= 2 and False))
    G.box(20, 330, 610, 100, "(n−2)/n · tolera 2 · penalización 6", 2, AMBL, size=24)
    G.text(960, 15, "RAID 10 · bandas sobre espejos", 3, 26, 'x')
    for j in range(2):
        G.rect(670 + j * 300, 50, 280, 260, 3, '#EEF3F8', 16)
        for k in range(2): disk(G, 680 + j * 300 + k * 135, 60, 125, 230, [("A" + str(j + 1), MIR), ("A" + str(j + 3), MIR)], 3)
        G.text(810 + j * 300, 300, f"espejo {j+1}", 3, 18, 'b', MUTE)
    G.box(670, 330, 590, 100, "50 % · mín. 4 · penalización 2", 4, GREENL, size=26, sub="BD transaccionales", subsize=18)
    G.box(20, 470, 1240, 110, "RAID 01: espejo de bandas (menos tolerante) · RAID 50 y 60", 5, CARD, size=26)

def r_ej(G):
    data = [("RAID 0", 24, "sin tolerancia", RED, 1), ("RAID 1 / 10", 12, "", BLUE, 2), ("RAID 5", 20, "tolera 1", '#9A6512', 3), ("RAID 6", 16, "tolera 2", GREEN, 4)]
    G.text(640, 25, "6 discos × 4 TB = 24 TB brutos", 0, 30, 'x')
    for i, (n, v, s, c, g) in enumerate(data):
        y = 80 + i * 130
        G.box(30, y, 230, 100, n, g, NAVY, '#FFFFFF', size=28)
        G.rect(290, y + 20, 25 * v, 60, g, [REDL, BLUEL, AMBL, GREENL][i], 10)
        G.text(310 + 25 * v, y + 50, f"{v} TB  {s}", g, 30, 'x', c, 'lm')

def r_spare(G):
    for i in range(4): disk(G, 30 + i * 120, 40, 100, 200, [("", DAT)] * 3, 1, None, dead=(i == 1))
    disk(G, 520, 40, 100, 200, [("spare", GREENL)] * 1, 1)
    G.arrow(570, 260, 190, 260, 1, label="entra solo")
    G.box(680, 40, 580, 200, "El RAID NO es una copia", 2, REDL, size=32, sub="borrados · corrupción · ransomware · desastres", subsize=20)
    G.box(30, 320, 400, 150, "Declustered", 3, BLUEL, size=30, sub="todos reconstruyen en paralelo", subsize=18)
    G.text(700, 300, "Erasure coding 8+3", 4, 26, 'x')
    for i in range(11): G.box(470 + i * 72, 330, 64, 80, "d" if i < 8 else "p", 4, DAT if i < 8 else PAR, size=20, r=6)
    G.text(860, 440, "cualesquiera 8 de 11 recuperan los datos", 4, 20, 'b', MUTE)
    G.box(30, 500, 1230, 90, "RAID-Z (ZFS): sin write hole · checksums contra corrupción silenciosa", 5, GREENL, size=24)

def c_thin(G):
    G.text(300, 30, "Thin provisioning", 1, 28, 'x')
    for i in range(3):
        G.rect(60 + i * 180, 80, 150, 300, 1, GREY, 10); G.rect(60 + i * 180, 380 - [80, 140, 50][i], 150, [80, 140, 50][i], 1, '#8DB4E8', 10)
        G.text(135 + i * 180, 400, "2 TB", 1, 20, 'b', MUTE)
    G.rect(30, 430, 560, 50, 2, AMBL, 8); G.rect(30, 430, 300, 50, 2, '#8DB4E8', 8)
    G.text(310, 455, "físico real: 3 TB · lógico: 6 TB", 2, 20, 'x')
    G.text(310, 515, "sobresuscripción → alertas · UNMAP", 2, 20, 'b', RED)
    G.box(660, 60, 600, 170, "Dedup + compresión", 3, GREENL, size=30, sub="2:1 a 5:1 (más en VDI)\ncifrados o comprimidos no se reducen", subsize=20)
    G.box(660, 260, 600, 170, "Instantáneas y clones", 4, BLUEL, size=30, sub="clones escribibles para pruebas\ninstantáneas inmutables", subsize=20)

def c_rep(G):
    G.box(30, 40, 260, 120, "Cabina A", 1, NAVY, '#FFFFFF', size=26); G.box(990, 40, 260, 120, "Cabina B", 1, NAVY, '#FFFFFF', size=26)
    G.arrow(295, 80, 985, 80, 1, label="1. escribe"); G.arrow(985, 130, 295, 130, 1, label="2. ok → confirma")
    G.text(640, 200, "Síncrona: RPO 0 · < 100-200 km", 1, 24, 'x', GREEN)
    G.box(30, 240, 260, 100, "Cabina A", 2, NAVY, '#FFFFFF', size=26); G.box(990, 240, 260, 100, "Cabina B", 2, NAVY, '#FFFFFF', size=26)
    G.arrow(295, 290, 985, 290, 2, dash=True, label="después")
    G.text(640, 365, "Asíncrona: sin límite · RPO > 0", 2, 24, 'x', '#9A6512')
    G.box(30, 410, 380, 110, "Sitio 1 (activo)", 3, GREENL, size=22); G.box(450, 410, 380, 110, "Sitio 2 (activo)", 3, GREENL, size=22)
    G.box(870, 410, 380, 110, "Testigo (3er sitio)", 3, AMBL, size=22)
    G.text(640, 560, "metro cluster · 3 centros: 2 síncronos + 1 asíncrono", 4, 22, 'b', MUTE)

def c_tier(G):
    lv = [("SSD NVMe", "caliente", '#E7A39C'), ("NL-SAS", "templado / frío", AMBL), ("Nube · cinta", "archivo", BLUEL)]
    for i, (t, s, f) in enumerate(lv):
        G.box(30, 30 + i * 110, 400, 95, t, 1, f, size=26, sub=s, subsize=18)
    G.arrow(460, 60, 460, 320, 1); G.text(560, 190, "Tiering", 1, 26, 'x', BLUE)
    G.box(660, 30, 600, 140, "ILM · HSM", 2, CARD, size=30, sub="mueve y deja un enlace", subsize=20)
    G.box(660, 190, 600, 140, "QoS", 3, GREENL, size=32, sub="límites de IOPS · vecino ruidoso", subsize=20)
    G.box(30, 380, 600, 200, "Cifrado en reposo", 4, NAVY, '#FFFFFF', size=30, sub="SED · TCG Opal · FIPS 140 · KMIP\nborrado criptográfico · mp.si.2", subsize=20)
    G.box(660, 380, 600, 200, "All-flash (AFA)", 5, AMBL, size=32, sub="PowerMax · AFF · Pure · FlashSystem", subsize=20)

def g_admin(G):
    st = ["Pool (RAID)", "LUN", "Masking + zoning", "Servidor"]
    for i, t in enumerate(st):
        G.box(20 + i * 320, 30, 290, 100, t, 1, BLUEL if i < 3 else NAVY, INK if i < 3 else '#FFFFFF', size=26)
        if i < 3: G.arrow(313 + i * 320, 80, 337 + i * 320, 80, 1)
    G.box(30, 170, 1230, 100, "Proteger · monitorizar · ajustar · firmware · migrar · CMDB", 2, CARD, size=26)
    for i, t in enumerate(["CloudIQ", "Active IQ", "InfoSight", "Pure1", "API REST"]):
        G.box(30 + i * 250, 300, 230, 80, t, 3, AMBL, size=22)
    G.box(30, 410, 600, 110, "SMI-S → Swordfish", 4, GREENL, size=30, sub="SNIA", subsize=20)
    for i, t in enumerate(["PV", "VG", "LV"]):
        G.box(680 + i * 200, 420, 170, 90, t, 5, BLUEL, size=32)
        if i < 2: G.arrow(853 + i * 200, 465, 877 + i * 200, 465, 5)
    G.text(960, 550, "LVM", 5, 24, 'x', BLUE)

def g_nube(G):
    cols = [("Bloques", "EBS · Managed Disks", BLUEL), ("Ficheros", "EFS · FSx · Azure Files", AMBL), ("Objetos", "S3 · Blob · GCS", GREENL)]
    for i, (t, s, f) in enumerate(cols):
        G.box(30 + i * 420, 30, 400, 140, t, 1, f, size=32, sub=s, subsize=20)
    for i, t in enumerate(["Estándar", "Poco frecuente", "Archivo (Glacier)"]):
        G.box(30 + i * 420, 210, 400, 80, t, 2, CARD, size=24)
        if i < 2: G.arrow(432 + i * 420, 250, 448 + i * 420, 250, 2)
    G.box(30, 320, 600, 90, "Storage Gateway · File Sync", 3, CARD, size=24)
    for i, t in enumerate(["StorageClass", "PVC", "PV", "CSI"]):
        G.box(30 + i * 310, 460, 290, 100, t, 4, NAVY, '#FFFFFF', size=28)
        if i < 3: G.arrow(323 + i * 310, 510, 337 + i * 310, 510, 4)

def v_que(G):
    for i, t in enumerate(["Cabina A", "Cabina B", "Cabina C"]):
        G.box(80 + i * 400, 440, 320, 110, t, 0, GREY, size=26)
    G.rect(80, 280, 1120, 120, 0, '#EEF3F8', 20); G.text(640, 340, "pool lógico único", 0, 30, 'x', BLUE)
    for i in range(3): G.line([(240 + i * 400, 440), (240 + i * 400, 400)], 0, MUTE, 3)
    for i in range(4):
        G.box(150 + i * 270, 120, 230, 90, f"vol. virtual {i+1}", 1, BLUEL, size=22); G.line([(265 + i * 270, 210), (265 + i * 270, 280)], 1, MUTE, 3)
    G.box(30, 20, 600, 80, "migración transparente · funciones homogéneas", 2, GREENL, size=22)
    G.box(660, 20, 600, 80, "capa extra: cuello de botella / SPOF", 3, REDL, size=22)
    G.text(640, 590, "SNIA: qué y dónde", 4, 24, 'x', MUTE)

def v_donde(G):
    G.box(30, 30, 380, 160, "Servidor", 1, BLUEL, size=34, sub="LVM · multirruta · hipervisor", subsize=20)
    G.box(450, 30, 380, 160, "Red", 3, AMBL, size=34, sub="IBM SVC · DataCore · VPLEX", subsize=20)
    G.box(870, 30, 390, 160, "Cabina", 2, GREENL, size=34, sub="pools · Hitachi VSP (externas)", subsize=20)
    # in-band
    G.text(320, 240, "En banda (simétrica)", 4, 24, 'x')
    G.box(220, 280, 200, 70, "servidor", 4, GREY, size=20); G.box(220, 400, 200, 70, "virtualizador", 4, AMBL, size=20); G.box(220, 520, 200, 60, "cabina", 4, GREY, size=20)
    G.arrow(320, 350, 320, 395, 4); G.arrow(320, 470, 320, 515, 4); G.text(470, 430, "datos + metadatos", 4, 18, 'b', MUTE, 'lm')
    G.text(960, 240, "Fuera de banda (asimétrica)", 5, 24, 'x')
    G.box(760, 280, 200, 70, "servidor", 5, GREY, size=20); G.box(1040, 280, 200, 70, "metadatos", 5, AMBL, size=20); G.box(760, 500, 200, 70, "cabina", 5, GREY, size=20)
    G.arrow(960, 315, 1035, 315, 5, both=True); G.arrow(860, 350, 860, 495, 5); G.text(880, 430, "datos directos", 5, 18, 'b', MUTE, 'lm')

def v_hyp(G):
    G.box(30, 30, 600, 140, "DFS · espacio de nombres global", 1, CARD, size=26, sub="VTL: discos que emulan cintas", subsize=20)
    for i, t in enumerate(["VMDK", "VHDX", "QCOW2"]):
        G.box(700 + i * 190, 30, 170, 100, t, 2, NAVY, '#FFFFFF', size=26, mono=True)
    G.text(970, 160, "VMware · Hyper-V · KVM", 2, 20, 'b', MUTE)
    G.box(30, 230, 1230, 120, "Datastores: VMFS · NFS · vSAN · CSV · SMB 3", 3, BLUEL, size=28)
    G.box(30, 400, 400, 160, "Storage vMotion", 4, GREENL, size=28, sub="sin parar la VM", subsize=18)
    G.box(450, 400, 400, 160, "Storage I/O Control", 4, CARD, size=26)
    G.box(870, 400, 390, 160, "vVols · SPBM", 4, AMBL, size=30, sub="cada disco, un objeto", subsize=18)

def v_sds(G):
    for i in range(4):
        G.box(80 + i * 290, 320, 250, 120, f"servidor x86 {i+1}", 1, GREY, size=22)
    G.rect(80, 230, 1120, 70, 1, BLUEL, 14); G.text(640, 265, "clúster distribuido · escala en horizontal", 1, 24, 'x')
    G.text(640, 40, "Ceph", 2, 34, 'x', BLUE)
    for i, (t, s) in enumerate([("RBD", "bloques"), ("CephFS", "ficheros"), ("RGW", "objetos S3")]):
        G.box(200 + i * 300, 80, 270, 110, t, 2, AMBL, size=28, sub=s, subsize=18)
    G.text(640, 210, "RADOS · CRUSH", 2, 20, 'b', MUTE)
    G.box(30, 480, 760, 110, "vSAN · S2D · Nutanix · GlusterFS · MinIO", 3, CARD, size=24)
    G.box(820, 480, 440, 110, "Storage Scale (GPFS) · Lustre · HDFS", 4, GREENL, size=22)

def v_hci(G):
    for i in range(4):
        x = 60 + i * 300
        G.rect(x, 40, 260, 300, 1, '#EEF3F8', 16)
        G.box(x + 15, 55, 230, 70, "cómputo", 1, BLUEL, size=22); G.box(x + 15, 140, 230, 70, "hipervisor", 1, AMBL, size=22); G.box(x + 15, 225, 230, 90, "discos locales", 1, GREENL, size=22)
    G.rect(60, 360, 1160, 50, 1, GREENL, 10); G.text(640, 385, "almacén distribuido compartido", 1, 22, 'x')
    G.box(30, 440, 400, 140, "Simple, sin SAN", 2, GREENL, size=26, sub="VDI · sedes · nube privada", subsize=18)
    G.box(450, 440, 400, 140, "Crecen juntos", 3, REDL, size=28, sub="→ HCI desagregada", subsize=18)
    G.box(870, 440, 390, 140, "Nutanix · vSAN · Azure Local", 4, NAVY, '#FFFFFF', size=22, sub="Proxmox + Ceph", subsize=18)

DIAG = {
 'Jerarquía del almacenamiento': a_jer, 'IOPS, throughput y latencia': a_iops, 'Discos duros (HDD)': a_hdd, 'Unidades SSD': a_ssd, 'NVMe y NVMe-oF': a_nvme,
 'Bloques, ficheros y objetos': a_tipos, 'DAS: conexión directa': a_das, 'NAS: almacenamiento en red': a_nas, 'Ventajas y tipos de NAS': a_nas2,
 'SAN: red de almacenamiento': a_san, 'Fibre Channel': a_fc, 'Puertos, zonificación y LUN masking': a_zone, 'Multirruta (MPIO)': a_mpio, 'iSCSI': a_iscsi,
 'FCoE, FCIP y NAS frente a SAN': a_vs,
 'Qué es RAID': r_que, 'RAID 0 y RAID 1': r_01, 'RAID 2, 3, 4 y 5': r_5, 'RAID 6, 10 y 01': r_6, 'Ejemplo con 6 discos de 4 TB': r_ej,
 'Hot spare, declustered y erasure coding': r_spare, 'Thin provisioning y reducción de datos': c_thin, 'Replicación entre cabinas': c_rep,
 'Tiering, QoS y cifrado': c_tier, 'Administración del almacenamiento': g_admin, 'Nube y contenedores': g_nube,
 'Virtualización del almacenamiento': v_que, 'Dónde se virtualiza': v_donde, 'Ficheros, cintas e hipervisores': v_hyp,
 'Almacenamiento definido por software': v_sds, 'Hiperconvergencia': v_hci,
}
