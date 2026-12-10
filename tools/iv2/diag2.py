# Esquemas del tema IV.2 (mismo kit que diag.py)
from diag import G, fnt, INK, MUTE, LINE, CARD, AMBER, BLUE, BLUEL, GREEN, GREENL, RED, REDL, AMBL, GREY, NAVY
import math
PURL = '#EAE3F7'

def q_sgbd(G):
    G.box(20, 40, 260, 110, "Usuarios", 0, GREY, size=30); G.box(20, 200, 260, 110, "Aplicaciones", 0, GREY, size=30)
    G.box(380, 80, 400, 200, "SGBD", 0, NAVY, '#FFFFFF', size=46, sub="interfaz SQL", subsize=26)
    G.arrow(285, 95, 370, 140, 0); G.arrow(285, 255, 370, 220, 0)
    G.box(430, 400, 300, 140, "Ficheros\nen disco", 1, GREY, size=28)
    G.arrow(580, 290, 580, 390, 1, label="independencia física")
    for i, t in enumerate(["Integridad", "Seguridad", "Concurrencia", "Recuperación"]):
        G.box(20 + (i % 2) * 175, 360 + (i // 2) * 100, 165, 80, t, 2, GREENL, size=22)
    G.text(1060, 30, "ANSI/SPARC", 3, 30, 'x', BLUE)
    for i, (t, s) in enumerate([("Externo", "vistas de cada usuario"), ("Conceptual", "modelo global"), ("Interno", "almacenamiento físico")]):
        G.box(860, 80 + i * 170, 400, 130, t, 3, [BLUEL, AMBL, GREY][i], size=32, sub=s, subsize=22)
        if i < 2: G.arrow(1060, 215 + i * 170, 1060, 245 + i * 170, 3, both=True)

def q_funciones(G):
    data = [("DDL", "definir", "CREATE · ALTER · DROP", 1, BLUEL), ("DML", "manipular", "SELECT · INSERT · UPDATE · DELETE · MERGE", 2, GREENL),
            ("DCL", "permisos", "GRANT · REVOKE", 3, AMBL), ("TCL", "transacciones", "COMMIT · ROLLBACK · SAVEPOINT", 3, REDL)]
    for i, (n, w, c, g, f) in enumerate(data):
        x = 20 + i * 322
        G.box(x, 30, 300, 120, n, g, NAVY, '#FFFFFF', size=46, wt='x')
        G.box(x, 165, 300, 190, w, g, f, size=30, sub=c, subsize=22)
    G.box(20, 400, 620, 200, "Almacenamiento eficiente", 4, CARD, size=30, sub="ficheros · bloques · buffer · índices", subsize=24)
    G.box(660, 400, 620, 200, "Utilidades", 5, CARD, size=30, sub="copias · cargas · reorganización · estadísticas · monitorización", subsize=22)

def q_componentes(G):
    G.text(640, 20, "SELECT …", 0, 30, 'm', MUTE)
    steps = [("Analizador", "sintáctico y semántico", 1), ("Optimizador", "elige el plan (CBO)", 2), ("Motor de ejecución", "ejecuta el plan", 1)]
    for i, (t, s, g) in enumerate(steps):
        G.box(40 + i * 420, 60, 370, 140, t, g, BLUEL if i != 1 else AMBL, size=32, sub=s, subsize=23)
        if i < 2: G.arrow(415 + i * 420, 130, 455 + i * 420, 130, g)
    G.box(470, 230, 370, 80, "Estadísticas", 2, GREENL, size=26)
    G.arrow(655, 225, 655, 205, 2)
    G.rect(40, 350, 1210, 250, 3, '#EEF3F8', 18); G.text(160, 380, "Gestor de almacenamiento", 3, 26, 'x', BLUE)
    for i, t in enumerate(["Transacciones", "Concurrencia", "Buffer pool", "Registro (log)", "Ficheros"]):
        G.box(60 + i * 238, 420, 220, 150, t, 3, CARD, size=24)
    G.box(1000, 220, 250, 100, "Diccionario · ODBC/JDBC", 4, CARD, size=22)

def q_cdb(G):
    G.rect(20, 20, 760, 600, 1, '#EEF3F8', 24); G.text(400, 55, "CDB (contenedora) · desde 12c", 1, 28, 'x', BLUE)
    G.box(50, 100, 330, 110, "CDB$ROOT", 1, NAVY, '#FFFFFF', size=28, mono=True)
    G.box(420, 100, 330, 110, "PDB$SEED", 1, GREY, size=28, mono=True, sub="plantilla", subsize=20)
    for i, t in enumerate(["PDB ventas", "PDB rrhh", "PDB web"]):
        G.box(50 + i * 240, 280, 220, 140, t, 1, AMBL, size=26, sub="conectable", subsize=20)
    G.text(400, 500, "una instancia · varias bases conectables", 1, 24, 'b', MUTE)
    G.box(820, 30, 460, 130, "19c (LTS) · 23ai → 26ai", 2, BLUEL, size=28)
    G.box(820, 190, 460, 130, "EE · SE2 · Express · Free", 3, CARD, size=26)
    G.box(820, 350, 460, 130, "RAC · Data Guard · ASM · RMAN", 4, GREENL, size=26, sub="Exadata · GoldenGate", subsize=22)
    G.box(820, 510, 460, 100, "PL/SQL · SQL*Plus · Data Pump", 5, CARD, size=24)

def q_da_dba(G):
    G.box(30, 30, 590, 330, "DA · administrador de datos", 1, BLUEL, size=32, sub="el dato como recurso de negocio\npolíticas · estándares · modelo corporativo · calidad · gobierno", subsize=24)
    G.box(660, 30, 590, 330, "DBA · administrador de BD", 2, AMBL, size=32, sub="aspectos técnicos\ndisponibilidad · rendimiento · integridad · seguridad · recuperabilidad", subsize=24)
    for i, t in enumerate(["CDO", "Data owners", "Data stewards"]):
        G.box(30 + i * 200, 410, 185, 90, t, 3, CARD, size=24)
    for i, t in enumerate(["Sistemas", "Desarrollo", "Data warehouse", "DBRE"]):
        G.box(660 + i * 150, 410, 140, 90, t, 4, GREENL, size=20)
    G.text(330, 560, "gobierno del dato", 3, 24, 'b', BLUE); G.text(955, 560, "tipos de DBA", 4, 24, 'b', GREEN)

def q_puertos(G):
    G.text(640, 20, "Puertos por defecto", 3, 32, 'x')
    for i, (n, p, f) in enumerate([("Oracle", "1521", REDL), ("SQL Server", "1433", BLUEL), ("PostgreSQL", "5432", BLUEL), ("MySQL", "3306", AMBL), ("MongoDB", "27017", GREENL)]):
        G.box(20 + i * 255, 70, 235, 190, n, 3, f, size=28, sub="", subsize=10)
        G.text(20 + i * 255 + 117, 205, p, 3, 46, 'x', INK)
    for i, (t, g) in enumerate([("Diseño físico y dimensionamiento", 1), ("Instalación y parámetros", 2), ("Almacenamiento", 4), ("Seguridad", 5)]):
        G.box(20 + i * 320, 330, 300, 130, t, g, CARD, size=26)
    G.text(640, 520, "memoria: SGA/PGA · shared_buffers · max server memory · innodb_buffer_pool_size", 2, 22, 'b', MUTE)
    G.text(640, 570, "juego de caracteres UTF-8 (AL32UTF8)", 2, 24, 'b', BLUE)

def q_inst_bd(G):
    G.rect(20, 20, 560, 470, 1, '#EEF3F8', 20); G.text(300, 55, "INSTANCIA", 1, 32, 'x', BLUE)
    G.box(50, 100, 500, 170, "Memoria", 1, AMBL, size=32, sub="SGA (compartida) + PGA (privada)", subsize=24)
    G.box(50, 300, 500, 160, "Procesos", 1, BLUEL, size=32, sub="DBWn · LGWR · CKPT · SMON · PMON · ARCn", subsize=22)
    G.rect(720, 20, 560, 470, 2, '#F3F7EF', 20); G.text(1000, 55, "BASE DE DATOS", 2, 32, 'x', GREEN)
    for i, t in enumerate(["Datos", "Control", "Redo log"]):
        G.box(750 + i * 170, 120, 160, 200, t, 2, CARD, size=26, sub="ficheros", subsize=20)
    G.text(1000, 400, "ficheros físicos en disco", 2, 24, 'b', MUTE)
    G.arrow(590, 250, 710, 250, 3, label="monta y abre")
    G.box(20, 520, 1260, 100, "RAC: varias instancias (servidores) → una sola base de datos compartida", 4, GREENL, size=28)

def q_sga(G):
    G.rect(20, 20, 1240, 380, 1, '#FDF4E3', 22); G.text(160, 55, "SGA · compartida", 1, 30, 'x', '#9A6512')
    G.box(50, 100, 380, 270, "Database buffer cache", 2, CARD, size=28, sub="bloques de datos leídos", subsize=22)
    G.rect(460, 100, 470, 270, 3, '#EEF3F8', 14); G.text(695, 125, "Shared pool", 3, 26, 'x', BLUE)
    G.box(480, 160, 430, 90, "Library cache", 3, CARD, size=24, sub="SQL analizado + planes", subsize=19)
    G.box(480, 265, 430, 90, "Caché del diccionario", 3, CARD, size=24)
    G.box(960, 100, 280, 120, "Redo log buffer", 4, CARD, size=24)
    G.box(960, 240, 280, 130, "Large · Java · Streams pool", 4, CARD, size=22)
    for i in range(3):
        G.box(80 + i * 420, 460, 340, 130, f"PGA {i+1}", 5, BLUEL, size=28, sub="privada de cada proceso servidor", subsize=20)

def q_procesos(G):
    G.box(450, 30, 380, 140, "SGA", 0, AMBL, size=40, sub="buffer cache · redo buffer", subsize=22)
    G.box(40, 420, 260, 130, "Datafiles", 1, GREY, size=28)
    G.box(370, 420, 260, 130, "Redo en línea", 2, GREY, size=28)
    G.box(700, 420, 260, 130, "Ficheros de control", 3, GREY, size=26)
    G.box(1030, 420, 240, 130, "Archivados", 5, GREY, size=28)
    G.circle(170, 290, 70, "DBWn", 1, BLUEL, size=26); G.arrow(170, 360, 170, 412, 1); G.arrow(470, 150, 230, 245, 1)
    G.circle(500, 290, 70, "LGWR", 2, BLUEL, size=26); G.arrow(500, 360, 500, 412, 2); G.arrow(560, 175, 510, 218, 2)
    G.text(585, 290, "al hacer COMMIT", 2, 22, 'b', MUTE, 'lm')
    G.circle(830, 290, 70, "CKPT", 3, BLUEL, size=26); G.arrow(830, 360, 830, 412, 3)
    G.line([(500, 555), (500, 600), (1150, 600)], 5, MUTE, 4); G.arrow(1150, 600, 1150, 558, 5)
    G.text(825, 625, "ARCn copia los redo llenos", 5, 22, 'b', MUTE)
    G.circle(1060, 120, 58, "SMON", 4, GREENL, size=24); G.circle(1200, 120, 58, "PMON", 4, GREENL, size=24)
    G.text(1130, 220, "recupera instancia · limpia procesos", 4, 20, 'b', MUTE)

def q_ficheros(G):
    G.box(30, 40, 330, 200, "Ficheros de datos", 1, BLUEL, size=30, sub="tablas e índices", subsize=24)
    G.box(30, 300, 150, 120, "control", 2, AMBL, size=26, mono=True); G.box(210, 300, 150, 120, "control", 2, AMBL, size=26, mono=True)
    G.text(195, 460, "multiplexados", 2, 22, 'b', MUTE)
    cx, cy, R = 720, 270, 160
    for i in range(3):
        a = -math.pi / 2 + i * 2 * math.pi / 3
        G.circle(cx + R * math.cos(a), cy + R * math.sin(a), 70, f"Grupo {i+1}", 3, GREENL, size=24)
        a2 = a + 2 * math.pi / 3
        G.arrow(cx + R * math.cos(a + 0.55), cy + R * math.sin(a + 0.55), cx + R * math.cos(a2 - 0.55), cy + R * math.sin(a2 - 0.55), 3, head=14)
    G.text(cx, cy, "redo en\nlínea", 3, 26, 'x')
    G.text(cx, 500, "uso circular", 3, 24, 'b', MUTE)
    G.box(980, 60, 290, 200, "Archivados", 4, GREY, size=30, sub="ARCHIVELOG · PITR · Data Guard", subsize=21)
    G.arrow(890, 200, 970, 170, 4)
    G.box(980, 300, 290, 280, "Otros", 5, CARD, size=30, sub="SPFILE · contraseñas · trazas · alert log", subsize=23)

def q_logica(G):
    G.rect(10, 10, 1270, 620, 0, '#EEF3F8', 22); G.text(110, 40, "Base de datos", 0, 28, 'x', BLUE)
    for i, (t, g) in enumerate([("SYSTEM", 1), ("SYSAUX", 1), ("UNDO", 2), ("TEMP", 1), ("USERS", 1)]):
        G.box(40 + i * 160, 80, 145, 80, t, g, AMBL if t == "UNDO" else CARD, size=22, mono=True)
    G.text(440, 190, "tablespaces → uno o varios datafiles", 1, 22, 'b', MUTE)
    G.rect(40, 230, 1210, 370, 3, '#E3ECF6', 18); G.text(160, 260, "Segmento (tabla)", 3, 24, 'x', BLUE)
    for e in range(2):
        G.rect(70 + e * 600, 300, 560, 270, 3, CARD, 14); G.text(170 + e * 600, 325, f"Extensión {e+1}", 3, 22, 'b', MUTE)
        for b in range(8):
            G.box(90 + e * 600 + (b % 4) * 132, 360 + (b // 4) * 100, 120, 85, "8 KB", 4, BLUEL, size=20, r=6)
    G.text(1000, 190, "esquema = objetos de un usuario", 5, 22, 'b', GREEN)

def q_dicc(G):
    G.circle(380, 330, 290, '', 3, '#EEF3F8')
    G.circle(380, 380, 200, '', 2, BLUEL)
    G.circle(380, 430, 110, '', 1, AMBL)
    G.text(380, 430, "USER_", 1, 34, 'x'); G.text(380, 250, "ALL_", 2, 34, 'x'); G.text(380, 90, "DBA_", 3, 34, 'x')
    G.text(380, 470, "mis objetos", 1, 20, 'b', MUTE); G.text(380, 285, "accesibles", 2, 20, 'b', MUTE); G.text(380, 125, "todos", 3, 20, 'b', MUTE)
    G.box(760, 60, 500, 260, "V$", 4, NAVY, '#FFFFFF', size=54, wt='x', sub="vistas dinámicas: V$SESSION · V$SQL · V$LOCK", subsize=22)
    G.box(760, 370, 500, 220, "Otros SGBD", 5, GREENL, size=30, sub="INFORMATION_SCHEMA (estándar)\npg_catalog (PostgreSQL)", subsize=24)

def q_arranque(G):
    st = [("SHUTDOWN", "", GREY, 0), ("NOMOUNT", "parámetros · SGA · procesos", BLUEL, 1), ("MOUNT", "lee ficheros de control", AMBL, 2), ("OPEN", "datos y redo abiertos", GREENL, 3)]
    for i, (n, s, f, g) in enumerate(st):
        x = 20 + i * 315; y = 300 - i * 80
        G.box(x, y, 290, 130, n, g, f, size=30, sub=s, subsize=20)
        if i < 3: G.arrow(x + 290, y + 40, x + 315, y - 30, g + 1)
    G.text(640, 470, "Parada: de la más suave a la más brusca", 4, 26, 'x')
    for i, (n, f) in enumerate([("NORMAL", CARD), ("TRANSACTIONAL", CARD), ("IMMEDIATE", GREENL), ("ABORT", REDL)]):
        G.box(20 + i * 320, 510, 300, 100, n, 4 if i < 3 else 5, f, size=26, mono=True)
    G.arrow(20, 625, 1260, 625, 4)

def q_sqlserver(G):
    G.rect(10, 10, 1270, 620, 0, '#EEF3F8', 22); G.text(170, 45, "Instancia SQL Server", 0, 28, 'x', BLUE)
    for i, (n, s, g) in enumerate([("master", "configuración · logins", 1), ("model", "plantilla", 2), ("msdb", "Agente · historial de copias", 2), ("tempdb", "temporal · se recrea", 2)]):
        G.box(40 + i * 310, 80, 290, 150, n, g, NAVY, '#FFFFFF', size=32, mono=True, sub=s, subsize=20)
    G.rect(40, 270, 1210, 330, 3, CARD, 18); G.text(220, 300, "Base de datos de usuario", 3, 26, 'x')
    G.box(70, 340, 270, 140, ".mdf", 3, BLUEL, size=40, mono=True, sub="datos principal", subsize=20)
    G.box(370, 340, 270, 140, ".ndf", 3, BLUEL, size=40, mono=True, sub="secundarios · filegroups", subsize=20)
    G.box(700, 340, 270, 140, ".ldf", 3, AMBL, size=40, mono=True, sub="registro de transacciones", subsize=20)
    G.box(1000, 340, 220, 140, "dbo", 4, GREENL, size=36, mono=True, sub="esquema", subsize=20)
    G.text(640, 550, "páginas de 8 KB · extensiones de 8 páginas = 64 KB", 4, 24, 'b', MUTE)

def q_modelos(G):
    cols = [("Simple", "el log se trunca solo", "sin copia del log · sin PITR", GREY, 1), ("Completo", "el log se guarda hasta copiarlo", "copia del log · PITR · AG y log shipping", GREENL, 2), ("Bulk-logged", "registro mínimo de operaciones masivas", "", AMBL, 3)]
    for i, (n, a, b, f, g) in enumerate(cols):
        x = 20 + i * 425
        G.box(x, 30, 400, 120, n, g, NAVY, '#FFFFFF', size=36)
        G.box(x, 170, 400, 200, a, g, f, size=26, sub=b, subsize=22)
        lvl = [0.25, 0.85, 0.6][i]
        G.rect(x + 60, 420, 280, 180, g, GREY, 10); G.rect(x + 60, 420 + 180 * (1 - lvl), 280, 180 * lvl, g, '#8DB4E8', 10)
        G.text(x + 200, 620 - 10, "tamaño del log", g, 20, 'b', MUTE)

def q_pg(G):
    G.rect(20, 20, 600, 300, 1, '#EEF3F8', 18); G.text(320, 50, "Clúster PostgreSQL (PGDATA)", 1, 24, 'x', BLUE)
    for i, t in enumerate(["bd1", "bd2", "bd3"]):
        G.box(40 + i * 195, 90, 180, 110, t, 1, CARD, size=26, mono=True, sub="esquema public", subsize=18)
    G.box(40, 220, 560, 80, "WAL → archivado → PITR y réplica", 2, AMBL, size=24)
    G.box(660, 20, 600, 140, "VACUUM", 3, GREENL, size=34, sub="limpia tuplas muertas del MVCC · autovacuum", subsize=22)
    G.text(640, 375, "pg_hba.conf", 4, 30, 'x', BLUE)
    cols = [("TYPE", "host"), ("DATABASE", "bd_app"), ("USER", "app"), ("ADDRESS", "10.0.0.0/24"), ("METHOD", "scram-sha-256")]
    x = 20
    for t, v in cols:
        w = 180 if t != "METHOD" else 300
        if t == "ADDRESS": w = 250
        G.box(x, 410, w, 110, v, 4, CARD, size=24, mono=True, sub=t, subsize=18)
        x += w + 12
    G.box(660, 180, 600, 140, "MySQL: binlog · slow log", 5, BLUEL, size=30, sub="my.cnf · redo y undo de InnoDB", subsize=22)

# ---------------- parte 2
def q_supervisa(G):
    tiles = [("Disponibilidad", "instancia · listener · conexiones", 1), ("Recursos", "CPU · memoria · IOPS · latencia", 2), ("Espacio", "tablespaces · logs · crecimiento", 2),
             ("Sesiones y bloqueos", "interbloqueos · esperas", 3), ("Consultas costosas", "CPU · lecturas · ejecuciones", 4), ("Copias y réplicas", "retraso · alert log · trabajos", 5)]
    for i, (t, s, g) in enumerate(tiles):
        x = 20 + (i % 3) * 425; y = 30 + (i // 3) * 300
        G.box(x, y, 400, 270, t, g, [BLUEL, AMBL, GREENL][i % 3], size=32, sub=s, subsize=23)

def q_awr(G):
    G.box(20, 200, 250, 160, "Instancia", 1, GREY, size=30)
    G.box(380, 60, 330, 160, "AWR", 1, AMBL, size=40, sub="instantánea cada hora", subsize=22)
    G.box(380, 340, 330, 160, "ASH", 1, BLUEL, size=40, sub="muestra cada segundo", subsize=22)
    G.box(820, 60, 440, 160, "ADDM", 1, GREENL, size=40, sub="diagnóstico + recomendaciones", subsize=22)
    G.arrow(275, 250, 370, 160, 1); G.arrow(275, 310, 370, 400, 1); G.arrow(715, 140, 810, 140, 1)
    G.text(1040, 270, "pack Diagnostics and Tuning", 1, 20, 'b', RED)
    for i, (t, s, g) in enumerate([("SQL Server", "DMV · Query Store · XEvents", 2), ("PostgreSQL", "pg_stat_statements", 3), ("MySQL", "performance_schema · slow log", 4)]):
        G.box(20 + i * 425, 540, 400, 90, t, g, CARD, size=24, sub=s, subsize=19)
    G.box(820, 340, 440, 150, "Zabbix · Prometheus · Grafana", 5, CARD, size=24)

def q_metodo(G):
    cx, cy, R = 300, 320, 200
    steps = ["Objetivo", "Línea base", "Cuello de botella", "Un cambio", "Medir"]
    for i, t in enumerate(steps):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        G.box(cx + R * math.cos(a) - 100, cy + R * math.sin(a) - 38, 200, 76, t, 1, BLUEL if i != 2 else AMBL, size=22)
    G.text(cx, cy, "iterativo", 1, 28, 'x', BLUE)
    G.text(cx, cy + 45, "análisis de esperas", 2, 20, 'b', MUTE)
    lv = [("Diseño", 700), ("SQL", 600), ("Memoria", 500), ("E/S", 400), ("SO y hardware", 300)]
    for i, (t, w) in enumerate(lv):
        G.box(1030 - w * 0.3, 30 + i * 105, w * 0.6, 90, t, 3, [REDL, AMBL, BLUEL, BLUEL, GREY][i], size=26)
    G.text(1030, 570, "de mayor a menor impacto", 3, 22, 'b', MUTE)
    G.text(1030, 610, "la mayoría: SQL ineficiente y mal diseño", 4, 22, 'b', RED)

def q_plan(G):
    G.box(450, 20, 380, 90, "SELECT", 0, NAVY, '#FFFFFF', size=32, mono=True)
    G.box(450, 170, 380, 100, "HASH JOIN", 3, AMBL, size=30, mono=True)
    G.arrow(640, 165, 640, 115, 3)
    G.box(80, 360, 450, 110, "TABLE ACCESS FULL", 1, BLUEL, size=24, mono=True, sub="pedidos (grande)", subsize=20)
    G.box(750, 360, 450, 110, "INDEX RANGE SCAN", 1, GREENL, size=24, mono=True, sub="clientes (por índice)", subsize=20)
    G.arrow(305, 355, 560, 275, 1); G.arrow(975, 355, 720, 275, 1)
    G.box(40, 520, 380, 100, "Nested loops", 2, CARD, size=26, sub="tabla pequeña + índice", subsize=20)
    G.box(450, 520, 380, 100, "Hash join", 3, CARD, size=26, sub="conjuntos grandes sin índice", subsize=20)
    G.box(860, 520, 380, 100, "EXPLAIN (ANALYZE)", 4, CARD, size=24, mono=True, sub="DBMS_XPLAN · SHOWPLAN", subsize=20)

def q_fallos(G):
    rows = [("Error de sentencia / proceso", "el SGBD lo gestiona", 1, GREY), ("Error de usuario", "Flashback · PITR · copia lógica", 2, REDL),
            ("Fallo de instancia", "recuperación automática (REDO + UNDO)", 3, AMBL), ("Fallo de soporte", "restaurar copia + aplicar logs", 4, BLUEL), ("Desastre · ransomware", "centro alternativo · copia inmutable", 5, NAVY)]
    for i, (a, b, g, f) in enumerate(rows):
        y = 20 + i * 122
        G.box(20, y, 480, 102, a, g, f, '#FFFFFF' if f == NAVY else INK, size=26)
        G.arrow(510, y + 51, 620, y + 51, g)
        G.box(630, y, 640, 102, b, g, CARD, size=25)
    G.text(260, 625, "↑ la causa más frecuente de pérdida", 2, 20, 'b', RED)

def q_rpo(G):
    G.line([(30, 200), (1250, 200)], 0, INK, 5)
    G.circle(250, 200, 18, '', 1, BLUE); G.text(250, 130, "última copia", 1, 24, 'b', BLUE)
    G.circle(640, 200, 24, '', 0, RED); G.text(640, 125, "FALLO", 0, 30, 'x', RED)
    G.circle(1050, 200, 18, '', 2, GREEN); G.text(1050, 130, "servicio restablecido", 2, 24, 'b', GREEN)
    G.rect(250, 240, 390, 60, 1, REDL, 10); G.text(445, 270, "RPO: datos que se pierden", 1, 24, 'x', RED)
    G.rect(640, 240, 410, 60, 2, AMBL, 10); G.text(845, 270, "RTO: tiempo de parada", 2, 24, 'x', '#9A6512')
    G.text(330, 365, "Recuperación de la instancia", 3, 26, 'x', INK, 'lm')
    G.box(30, 400, 560, 100, "T1 confirmada → REDO (roll forward)", 3, GREENL, size=24)
    G.box(30, 515, 560, 100, "T2 sin confirmar → UNDO (roll back)", 3, REDL, size=24)
    G.box(660, 400, 600, 100, "Soportes: restaurar + aplicar logs", 4, BLUEL, size=24)
    G.box(660, 515, 600, 100, "PITR: hasta un momento (requiere archivar logs)", 5, AMBL, size=23)

def q_fis_log(G):
    G.box(20, 20, 610, 130, "FÍSICAS", 1, NAVY, '#FFFFFF', size=40, sub="ficheros a nivel de bloque", subsize=24)
    G.box(650, 20, 610, 130, "LÓGICAS (exportación)", 3, BLUEL, size=36, sub="datos + definiciones (SQL)", subsize=24)
    for i, (t, ok, g) in enumerate([("rápidas · bases grandes", True, 1), ("PITR con los logs", True, 1), ("RMAN · BACKUP · pg_basebackup · XtraBackup", None, 2)]):
        G.box(20, 180 + i * 125, 610, 105, t, g, GREENL if ok else CARD, size=25)
    for i, (t, ok, g) in enumerate([("Data Pump · pg_dump · mysqldump", None, 3), ("portables · un objeto suelto", True, 4), ("lentas · SIN PITR", False, 4)]):
        G.box(650, 180 + i * 125, 610, 105, t, g, GREENL if ok else (REDL if ok is False else CARD), size=25)
    G.text(640, 600, "las lógicas complementan, no sustituyen", 5, 26, 'x', BLUE)

def q_frio(G):
    G.box(40, 40, 560, 400, "EN FRÍO", 1, GREY, size=40, sub="base parada\nficheros consistentes\nsencilla · hay parada de servicio", subsize=26)
    G.box(680, 40, 560, 400, "EN CALIENTE", 2, AMBL, size=40, sub="base abierta\nficheros inconsistentes\nsin parada", subsize=26)
    G.box(680, 470, 560, 140, "+ aplicar los logs generados", 3, GREENL, size=28, sub="modo archivado · lo habitual 24×7", subsize=22)

def q_incr(G):
    days = ["Dom", "Lun", "Mar", "Mié", "Jue"]
    G.text(120, 40, "", 0)
    for i, d in enumerate(days):
        G.text(330 + i * 200, 30, d, 0, 26, 'x', MUTE)
    G.text(130, 120, "Incremental", 2, 28, 'x', INK)
    G.text(130, 300, "Diferencial", 3, 28, 'x', INK)
    for i in range(5):
        x = 260 + i * 200
        if i == 0:
            G.box(x, 75, 150, 90, "COMPLETA", 1, NAVY, '#FFFFFF', size=20); G.box(x, 255, 150, 90, "COMPLETA", 1, NAVY, '#FFFFFF', size=20)
        else:
            G.rect(x, 95, 60, 50, 2, BLUEL, 6)
            G.rect(x, 300 - 15 * i, 50 + 25 * i, 30 * i, 3, AMBL, 6)
    G.box(20, 420, 610, 180, "Restaurar el jueves (incremental)", 2, CARD, size=26, sub="completa + lun + mar + mié + jue (todas, en orden)", subsize=22)
    G.box(660, 420, 610, 180, "Restaurar el jueves (diferencial)", 3, CARD, size=26, sub="completa + la última diferencial", subsize=22)
    G.text(640, 625, "RMAN: nivel 0 (base) · nivel 1 diferencial (por defecto) o acumulativa", 4, 22, 'b', BLUE)

def q_estrategia(G):
    G.line([(30, 160), (1250, 160)], 0, INK, 4)
    for i, d in enumerate(["Dom", "Lun", "Mar", "Mié", "Jue", "Vie", "Sáb"]):
        x = 70 + i * 175
        G.text(x, 110, d, 0, 24, 'x', MUTE)
        if i == 0: G.box(x - 70, 190, 140, 90, "Completa", 1, NAVY, '#FFFFFF', size=20)
        else: G.box(x - 70, 190, 140, 90, "Incr./dif.", 2, AMBL, size=20)
        for j in range(5):
            G.rect(x - 60 + j * 26, 310, 14, 40, 3, BLUEL, 3)
    G.text(640, 380, "log de transacciones cada pocos minutos", 3, 24, 'b', BLUE)
    G.box(20, 430, 610, 180, "Retención · lógicas · fuera de las instalaciones", 4, GREENL, size=26)
    G.box(660, 430, 610, 180, "Completa sintética", 5, CARD, size=28, sub="completa anterior + incrementales, sin releer el origen", subsize=22)

def q_rman(G):
    G.box(470, 200, 340, 160, "RMAN", 0, NAVY, '#FFFFFF', size=44, sub="caliente · por bloque · cifrado", subsize=22)
    G.box(30, 40, 360, 130, "Retención", 2, CARD, size=28, sub="redundancia o ventana", subsize=22)
    G.box(30, 230, 360, 130, "FRA", 3, AMBL, size=32, sub="Fast Recovery Area", subsize=22)
    G.box(900, 40, 360, 130, "Catálogo", 2, CARD, size=28, sub="fichero de control u otra BD", subsize=20)
    G.box(900, 230, 360, 130, "Cintas · SBT", 3, CARD, size=28, sub="Veeam · NetBackup…", subsize=20)
    G.arrow(395, 105, 465, 230, 2); G.arrow(395, 295, 465, 285, 3); G.arrow(895, 105, 815, 230, 2); G.arrow(895, 295, 815, 285, 3)
    G.text(640, 405, "BACKUP · RESTORE · RECOVER · LIST · DELETE OBSOLETE · CROSSCHECK", 4, 22, 'm', MUTE)
    G.text(640, 460, "Flashback: sin restaurar copias", 5, 26, 'x', BLUE)
    for i, t in enumerate(["Query (AS OF)", "Table", "Drop (papelera)", "Database"]):
        G.box(20 + i * 318, 500, 300, 110, t, 5, GREENL, size=25)

def q_321(G):
    for i in range(3):
        G.box(40 + i * 200, 60, 170, 170, f"Copia {i+1}", 1, BLUEL if i else AMBL, size=26, sub="original" if i == 0 else "", subsize=20)
    G.text(330, 270, "3 copias", 2, 32, 'x', BLUE)
    G.box(700, 60, 260, 170, "Disco", 2, CARD, size=30); G.box(990, 60, 260, 170, "Cinta / nube", 2, CARD, size=28)
    G.text(975, 270, "2 soportes", 2, 32, 'x', BLUE)
    G.box(40, 330, 570, 150, "1 fuera de las instalaciones", 2, GREENL, size=30)
    G.box(660, 330, 280, 150, "+1 inmutable", 2, AMBL, size=28, sub="WORM · air gap", subsize=20)
    G.box(970, 330, 280, 150, "0 errores", 2, GREENL, size=30, sub="restauraciones", subsize=20)
    G.box(40, 520, 400, 100, "Probar la restauración", 3, REDL, size=26)
    G.box(460, 520, 400, 100, "Cifrar + guardar claves", 4, CARD, size=26)
    G.box(880, 520, 370, 100, "ENS mp.info.6", 5, NAVY, '#FFFFFF', size=28)

def q_ha(G):
    G.text(320, 20, "Activo-pasivo", 1, 30, 'x')
    G.box(40, 70, 240, 130, "Nodo A", 1, GREENL, size=28, sub="activo", subsize=22)
    G.box(360, 70, 240, 130, "Nodo B", 1, GREY, size=28, sub="en espera", subsize=22)
    G.box(170, 320, 300, 110, "Disco compartido", 2, REDL, size=26, sub="punto único de fallo", subsize=20)
    G.arrow(160, 205, 260, 310, 1); G.arrow(480, 205, 380, 310, 1, dash=True)
    G.text(320, 470, "si A cae, la instancia arranca en B", 1, 22, 'b', MUTE)
    G.text(960, 20, "Oracle RAC · activo-activo", 3, 30, 'x')
    for i in range(3):
        G.box(690 + i * 200, 70, 180, 130, f"Inst. {i+1}", 3, GREENL, size=26)
        G.arrow(780 + i * 200, 205, 960, 310, 3)
    G.box(810, 320, 300, 110, "Una base de datos", 3, BLUEL, size=26)
    G.line([(700, 240), (1260, 240)], 3, AMBER, 3); G.text(980, 260, "Cache Fusion", 3, 20, 'b', '#9A6512')
    G.box(40, 520, 1220, 100, "Replicación a base en espera (standby), incluso en otro CPD", 4, AMBL, size=28)

def q_sync(G):
    G.text(320, 20, "Síncrona", 1, 32, 'x', GREEN); G.text(960, 20, "Asíncrona", 2, 32, 'x', '#9A6512')
    for k, (x0, g) in enumerate([(40, 1), (680, 2)]):
        G.box(x0, 60, 220, 90, "App", g, GREY, size=26); G.box(x0 + 380, 60, 200, 90, "Primaria", g, BLUEL, size=24)
        G.box(x0 + 380, 330, 200, 90, "Secundaria", g, BLUEL, size=24)
        G.line([(x0 + 110, 150), (x0 + 110, 460)], g, LINE, 2); G.line([(x0 + 480, 150), (x0 + 480, 320)], g, LINE, 2)
    G.arrow(150, 180, 515, 180, 1, label="1. COMMIT"); G.arrow(560, 200, 560, 320, 1); G.text(610, 260, "2", 1, 24, 'x')
    G.arrow(515, 430, 150, 430, 1, label="3. OK (tras la secundaria)")
    G.arrow(790, 180, 1155, 180, 2, label="1. COMMIT"); G.arrow(1155, 230, 790, 230, 2, label="2. OK")
    G.arrow(1200, 260, 1200, 320, 2, dash=True); G.text(1235, 290, "3", 2, 24, 'x')
    G.box(40, 490, 580, 120, "RPO = 0 · más latencia", 1, GREENL, size=28, sub="distancias cortas", subsize=22)
    G.box(680, 490, 580, 120, "Más rendimiento · RPO > 0", 2, AMBL, size=28, sub="largas distancias", subsize=22)

def q_switch(G):
    G.box(30, 30, 590, 230, "Switchover", 2, GREENL, size=36, sub="planificado · sin pérdida · mantenimiento", subsize=24)
    G.box(660, 30, 590, 230, "Failover", 3, AMBL, size=36, sub="no planificado · puede perder datos si es asíncrona", subsize=24)
    G.box(120, 330, 280, 140, "Primaria A", 4, REDL, size=28, sub="acepta escrituras", subsize=20)
    G.box(880, 330, 280, 140, "Primaria B", 4, REDL, size=28, sub="acepta escrituras", subsize=20)
    G.line([(400, 400), (880, 400)], 4, RED, 3); G.text(640, 370, "red cortada", 4, 24, 'x', RED)
    G.text(640, 440, "SPLIT BRAIN", 4, 30, 'x', RED)
    G.box(200, 520, 880, 100, "Quórum · testigo (witness) · fencing / STONITH", 4, GREENL, size=28)

def q_cifrado(G):
    xs = [("Cliente", 40), ("Red", 360), ("Servidor SGBD", 680), ("Disco y copias", 1000)]
    for t, x in xs:
        G.box(x, 40, 260, 110, t, 0, GREY, size=26)
    G.arrow(305, 95, 355, 95, 0); G.arrow(625, 95, 675, 95, 0); G.arrow(945, 95, 995, 95, 0)
    G.box(360, 200, 260, 110, "TLS", 5, GREENL, size=34, sub="en tránsito", subsize=20)
    G.box(1000, 200, 260, 110, "TDE", 3, AMBL, size=34, sub="en reposo", subsize=20)
    G.rect(40, 360, 1220, 90, 4, BLUEL, 14); G.text(650, 405, "Always Encrypted: cifrado en el cliente, el SGBD nunca ve el dato en claro", 4, 24, 'x')
    G.box(40, 500, 590, 110, "Mínimo privilegio · roles", 1, CARD, size=26, sub="nunca SYS / sa / postgres para las apps", subsize=20)
    G.box(660, 500, 600, 110, "Seguridad por fila (VPD, RLS)", 2, CARD, size=26, sub="Database Vault · PAM", subsize=20)

def q_migracion(G):
    G.box(30, 60, 300, 180, "Oracle", 2, REDL, size=40, sub="PL/SQL", subsize=24)
    G.box(470, 60, 340, 180, "ora2pg", 2, AMBL, size=36, sub="esquema · código · datos", subsize=22)
    G.box(950, 60, 300, 180, "PostgreSQL", 2, BLUEL, size=34, sub="PL/pgSQL", subsize=24)
    G.arrow(335, 150, 460, 150, 2); G.arrow(815, 150, 940, 150, 2)
    G.text(640, 285, "menos coste de licencias · validación exhaustiva", 2, 22, 'b', MUTE)
    G.box(30, 340, 400, 120, "Upgrade", 1, CARD, size=30, sub="AutoUpgrade · pg_upgrade · marcha atrás", subsize=20)
    G.box(450, 340, 400, 120, "Entornos", 3, CARD, size=30, sub="datos enmascarados · PDB · IaC", subsize=20)
    G.box(870, 340, 380, 120, "Ciclo de vida (ILM)", 4, CARD, size=28, sub="archivado y purga", subsize=20)
    G.box(30, 500, 1220, 110, "Licencias: por núcleo (factor Oracle) · usuario · servidor + CAL · opciones de pago", 5, GREENL, size=26)

DIAG = {
 'Qué es un SGBD': q_sgbd, 'Funciones del SGBD': q_funciones, 'Componentes de un SGBD relacional': q_componentes, 'Oracle Database': q_cdb,
 'El administrador de bases de datos': q_da_dba, 'Funciones del DBA (I)': q_puertos, 'Instancia frente a base de datos': q_inst_bd,
 'Memoria: SGA y PGA': q_sga, 'Procesos en segundo plano': q_procesos, 'Ficheros físicos de Oracle': q_ficheros, 'Estructura lógica': q_logica,
 'Diccionario de datos': q_dicc, 'Arranque y parada de Oracle': q_arranque, 'SQL Server: bases y ficheros': q_sqlserver,
 'Modelos de recuperación de SQL Server': q_modelos, 'PostgreSQL y MySQL por dentro': q_pg,
 'Qué se supervisa': q_supervisa, 'Herramientas de monitorización': q_awr, 'Metodología del ajuste': q_metodo, 'El plan de ejecución': q_plan,
 'Tipos de fallos': q_fallos, 'RPO, RTO y recuperación': q_rpo, 'Copias físicas y lógicas': q_fis_log, 'En caliente y en frío': q_frio,
 'Completa, incremental y diferencial': q_incr, 'Una estrategia típica': q_estrategia, 'Oracle RMAN y Flashback': q_rman,
 'Buenas prácticas de copias': q_321, 'HA y recuperación ante desastres': q_ha, 'Replicación síncrona y asíncrona': q_sync,
 'Conmutación y cerebro dividido': q_switch, 'Autorización y cifrado': q_cifrado, 'Migraciones, entornos y licencias': q_migracion,
}
