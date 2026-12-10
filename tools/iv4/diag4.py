# Esquemas del tema IV.4
from diag import G, fnt, INK, MUTE, LINE, CARD, AMBER, BLUE, BLUEL, GREEN, GREENL, RED, REDL, AMBL, GREY, NAVY
import math

def c_que(G):
    G.box(450, 220, 380, 160, "Gestión de la configuración", 1, NAVY, '#FFFFFF', size=30, sub="modelo lógico actualizado", subsize=20)
    acts = ["Identificar", "Controlar", "Registrar", "Informar", "Verificar"]
    for i, t in enumerate(acts):
        G.box(30 + i * 250, 30, 230, 80, t, 2, BLUEL, size=24)
        G.arrow(145 + i * 250, 115, 640, 215, 2, head=12)
    for i, (t, s) in enumerate([("Incidencias", "qué está afectado"), ("Problemas", "causas"), ("Cambios", "análisis de impacto")]):
        G.box(30 + i * 420, 470, 390, 120, t, 3, AMBL if t == "Cambios" else CARD, size=28, sub=s, subsize=20)
        G.arrow(640, 385, 225 + i * 420, 465, 3, head=12)
    G.box(900, 250, 360, 100, "Solo lo autorizado", 4, GREENL, size=26)

def c_ci(G):
    G.box(40, 40, 300, 110, "Sede electrónica", 1, AMBL, size=26, sub="servicio", subsize=18)
    G.box(40, 250, 300, 110, "App de nómina", 1, BLUEL, size=26, sub="aplicación", subsize=18)
    G.box(500, 250, 300, 110, "Servidor X", 1, GREY, size=28, sub="hardware", subsize=18)
    G.box(500, 40, 300, 110, "Base de datos Z", 1, BLUEL, size=26, sub="software", subsize=18)
    G.box(500, 460, 300, 110, "Conmutador Y", 1, GREY, size=26, sub="red", subsize=18)
    G.arrow(345, 95, 495, 95, 3, label="depende de"); G.arrow(345, 305, 495, 305, 3, label="se ejecuta en")
    G.arrow(650, 365, 650, 455, 3, both=True); G.text(760, 410, "conectado a", 3, 22, 'b', MUTE)
    G.box(880, 40, 380, 260, "Atributos", 2, CARD, size=28, sub="ID único · tipo · versión · nº de serie\nubicación · propietario · estado", subsize=21)
    G.box(880, 330, 380, 120, "ITAM", 4, AMBL, size=30, sub="valor · contratos · licencias (SAM)", subsize=18)
    G.box(880, 470, 380, 120, "Configuración", 4, BLUEL, size=28, sub="técnica · relaciones", subsize=18)
    G.text(190, 470, "ratón: activo, no CI", 5, 22, 'b', MUTE); G.text(190, 520, "ANS: CI, no activo", 5, 22, 'b', MUTE)

def c_cmdb(G):
    G.rect(260, 40, 760, 380, 2, '#EEF3F8', 20); G.text(640, 75, "CMS", 2, 32, 'x', BLUE)
    for i in range(3): G.box(300 + i * 240, 120, 210, 120, f"CMDB {i+1}", 1, NAVY, '#FFFFFF', size=26)
    for i, t in enumerate(["Inventario", "Directorio", "Nube", "Monitorización"]):
        G.box(290 + i * 180, 280, 170, 80, t, 2, CARD, size=20)
    G.box(30, 120, 200, 200, "DML", 3, AMBL, size=36, sub="software autorizado", subsize=18)
    G.box(1050, 120, 210, 200, "Modelo", 4, CARD, size=30, sub="clases · relaciones · CIM · CMDBf", subsize=18)
    G.box(260, 460, 760, 150, "Mapa del servicio", 5, GREENL, size=32, sub="impacto y causas de un servicio de negocio", subsize=22)

def c_disc(G):
    G.box(30, 40, 340, 140, "Discovery", 1, NAVY, '#FFFFFF', size=34, sub="agentes · SNMP · WMI · SSH · API", subsize=18)
    for i, t in enumerate(["Servidores", "Red", "VMs", "Nube"]):
        G.box(480 + i * 200, 40, 180, 80, t, 1, GREY, size=22)
    G.arrow(375, 80, 475, 80, 1)
    G.box(480, 200, 780, 110, "Mapa de dependencias → reconciliación con la CMDB", 2, BLUEL, size=26)
    G.box(30, 360, 600, 110, "CMDB desactualizada = sin confianza", 3, REDL, size=28)
    for i, t in enumerate(["ServiceNow", "BMC Helix", "Jira Assets", "GLPI", "iTop", "NetBox"]):
        G.box(30 + i * 207, 510, 195, 90, t, 4, AMBL if i < 3 else GREENL, size=22)

def c_act(G):
    st = ["Planificación", "Identificación", "Control", "Contabilidad del estado", "Verificación y auditoría"]
    cx, cy, R = 640, 310, 240
    for i, t in enumerate(st):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        G.box(cx + R * 1.5 * math.cos(a) - 160, cy + R * math.sin(a) - 50, 320, 100, f"{i+1}. {t}", i + 1, [GREY, BLUEL, AMBL, BLUEL, GREENL][i], size=24)
    G.circle(cx, cy, 90, "CMDB", 0, NAVY, '#FFFFFF', size=30)

def c_base(G):
    G.line([(40, 160), (1240, 160)], 0, INK, 4)
    for i, (x, t) in enumerate([(150, "v1"), (550, "v2"), (950, "v3")]):
        G.box(x - 90, 110, 180, 100, "Línea base " + t, 1, NAVY, '#FFFFFF', size=20)
    G.arrow(250, 240, 450, 240, 2, label="cambio"); G.arrow(450, 290, 250, 290, 2, label="si falla, restaurar")
    G.box(30, 370, 600, 110, "Exactitud · no autorizados · cobertura", 3, CARD, size=24)
    for i, t in enumerate(["op.exp.1 inventario", "op.exp.2-3 configuración", "op.exp.5 cambios"]):
        G.box(660 + (i % 2) * 305 if i < 2 else 660, 370 + (i // 2) * 120, 290 if i < 2 else 595, 100, t, 4, GREENL, size=22)

def c_iac(G):
    G.box(30, 40, 260, 120, "Git", 1, NAVY, '#FFFFFF', size=34, sub="config. como código", subsize=18)
    G.box(420, 40, 300, 120, "Estado deseado", 2, BLUEL, size=26, sub="declarativo", subsize=18)
    G.arrow(295, 100, 415, 100, 1)
    for i in range(3):
        G.box(860, 20 + i * 70, 200, 60, f"servidor {i+1}", 3, GREENL, size=20)
        G.arrow(725, 100, 855, 50 + i * 70, 3, head=12)
    G.text(1160, 100, "idempotente", 3, 24, 'x', GREEN)
    G.box(860, 260, 200, 60, "servidor 4", 4, REDL, size=20); G.text(1160, 290, "deriva", 4, 24, 'x', RED)
    G.arrow(725, 140, 855, 290, 4, dash=True)
    G.box(30, 400, 560, 160, "Mutable", 5, GREY, size=30, sub="se parchea en producción", subsize=22)
    G.box(690, 400, 560, 160, "Inmutable", 5, GREENL, size=30, sub="se sustituye por imagen nueva", subsize=22)

def c_tools(G):
    G.box(30, 40, 580, 260, "Ansible", 1, REDL, size=44, sub="2012 · sin agente · SSH / WinRM\nplaybooks YAML · AWX", subsize=22)
    G.box(670, 40, 280, 120, "Puppet", 2, AMBL, size=30, sub="2005 · agente", subsize=18)
    G.box(980, 40, 280, 120, "Chef", 3, AMBL, size=30, sub="2009 · Ruby", subsize=18)
    G.box(670, 180, 280, 120, "Salt", 4, CARD, size=30); G.box(980, 180, 280, 120, "CFEngine", 4, CARD, size=26, sub="1993", subsize=18)
    G.text(320, 350, "PUSH", 5, 30, 'x', BLUE); G.text(960, 350, "PULL", 5, 30, 'x', GREEN)
    G.box(160, 390, 320, 90, "Control", 5, NAVY, '#FFFFFF', size=26)
    for i in range(3): G.box(60 + i * 180, 530, 160, 70, "nodo", 5, CARD, size=20); G.arrow(320, 485, 140 + i * 180, 525, 5, head=12)
    G.box(800, 390, 320, 90, "Servidor", 5, NAVY, '#FFFFFF', size=26)
    for i in range(3): G.box(700 + i * 180, 530, 160, 70, "agente", 5, CARD, size=20); G.arrow(780 + i * 180, 525, 960, 485, 5, head=12)

def c_red(G):
    G.box(450, 40, 380, 120, "Equipos de red", 0, GREY, size=30)
    for i, (t, s, g) in enumerate([("Copias", "Oxidized · RANCID", 1), ("Automatización", "Ansible · NAPALM · Nornir", 2), ("API", "NETCONF · RESTCONF · gNMI · SDN", 3), ("Cumplimiento", "vs configuración de referencia", 4)]):
        G.box(30 + i * 315, 300, 300, 200, t, g, [BLUEL, AMBL, GREENL, CARD][i], size=28, sub=s, subsize=20)
        G.arrow(640, 165, 180 + i * 315, 295, g, head=12)

def c_cambio(G):
    G.box(30, 40, 600, 220, "Cambio", 1, NAVY, '#FFFFFF', size=44, sub="añadir · modificar · eliminar\nalgo que afecta a un servicio", subsize=22)
    G.box(660, 40, 600, 220, "Change enablement", 2, BLUEL, size=32, sub="ITIL 4 (antes control / gestión de cambios)", subsize=20)
    G.box(30, 300, 1230, 110, "Maximizar cambios exitosos: riesgos · autorización · calendario", 3, AMBL, size=28)
    G.line([(200, 520), (1080, 520)], 4, INK, 4)
    G.line([(640, 520), (640, 600)], 4, INK, 4)
    G.box(100, 440, 260, 70, "Necesidad de cambio", 4, GREENL, size=20); G.box(920, 440, 260, 70, "Estabilidad", 4, GREENL, size=22)

def c_tipos(G):
    G.box(30, 40, 390, 420, "Estándar", 1, GREENL, size=38, sub="bajo riesgo · frecuente\npreautorizado\nmodelo de cambio", subsize=24)
    G.box(30, 480, 390, 120, "alta usuario · catálogo · parches", 2, CARD, size=20)
    G.box(445, 40, 390, 420, "Normal", 3, BLUEL, size=38, sub="planificar · evaluar\nautorizar según riesgo\nmenor · significativo · mayor", subsize=24)
    G.box(445, 480, 390, 120, "Autoridad de cambio · CAB", 3, CARD, size=22)
    G.box(860, 40, 390, 420, "Emergencia", 4, REDL, size=38, sub="lo antes posible\nECAB · documentación posterior", subsize=24)
    G.box(860, 480, 390, 120, "muchos = mala planificación", 5, AMBL, size=22)

def c_proc1(G):
    st = [("1. RFC", 1), ("2. Filtrado", 2), ("3. Evaluación", 3), ("4. Autorización", 5)]
    for i, (t, g) in enumerate(st):
        G.box(30 + i * 320, 40, 290, 110, t, g, [BLUEL, GREY, AMBL, GREENL][i], size=28)
        if i < 3: G.arrow(325 + i * 320, 95, 345 + i * 320, 95, st[i + 1][1])
    G.box(30, 190, 290, 150, "", 1, CARD); G.text(175, 265, "descripción\njustificación\nCI · urgencia", 1, 20, 'b', MUTE)
    G.box(670, 190, 290, 150, "", 3, CARD); G.text(815, 265, "impacto (CMDB)\nriesgo · recursos\nbeneficio", 3, 20, 'b', MUTE)
    rs = ["Raised", "Reason", "Return", "Risks", "Resources", "Responsible", "Relationship"]
    for i, t in enumerate(rs): G.box(30 + i * 177, 390, 165, 80, t, 4, AMBL, size=20)
    G.text(640, 495, "las 7 R", 4, 24, 'x', '#9A6512')
    G.box(990, 190, 260, 150, "CAB", 5, NAVY, '#FFFFFF', size=34, sub="asesora", subsize=20)
    G.box(330, 530, 620, 80, "ITIL 4: descentralizar y automatizar", 5, GREENL, size=24)

def c_proc2(G):
    G.line([(40, 120), (1240, 120)], 1, INK, 4)
    G.rect(300, 80, 220, 80, 1, GREENL, 8); G.text(410, 120, "ventana", 1, 22, 'x')
    G.rect(700, 80, 300, 80, 1, REDL, 8); G.text(850, 120, "congelación", 1, 22, 'x', RED)
    G.text(640, 50, "FSC: calendario de cambios", 1, 24, 'x', BLUE)
    G.box(30, 210, 380, 130, "6. Construir y probar", 2, BLUEL, size=26, sub="plan de implantación", subsize=20)
    G.box(30, 360, 380, 110, "Plan de marcha atrás", 2, AMBL, size=26, sub="copias · instantáneas", subsize=20)
    G.box(450, 210, 380, 130, "7. Implantar y verificar", 3, GREENL, size=26)
    G.arrow(640, 345, 640, 400, 3); G.box(450, 400, 380, 70, "si falla → marcha atrás", 3, REDL, size=22)
    G.box(870, 210, 380, 260, "8. PIR", 4, NAVY, '#FFFFFF', size=38, sub="¿objetivo? ¿efectos?\nactualizar CMDB · cierre", subsize=22)

def c_ind(G):
    for i, t in enumerate(["Configuración", "Versiones", "Incidencias", "Problemas", "Seguridad"]):
        G.box(30 + i * 250, 30, 230, 80, t, 1, CARD, size=22)
    G.box(30, 150, 1230, 150, "ENS op.exp.5", 2, NAVY, '#FFFFFF', size=34, sub="aprobación · pruebas fuera de producción · reversibilidad · documentación", subsize=22)
    G.box(30, 340, 600, 130, "Tasa de fallos en los cambios", 3, REDL, size=28, sub="métrica DORA", subsize=20)
    G.box(660, 340, 600, 130, "Marchas atrás · incidencias por cambios", 3, CARD, size=24)
    G.box(30, 500, 1230, 100, "Emergencia · no autorizados · lead time · % estándar", 4, AMBL, size=26)

def c_vers(G):
    G.box(30, 40, 560, 150, "Versión (release)", 1, AMBL, size=32, sub="poner a disposición: decisión de negocio", subsize=20)
    G.box(690, 40, 560, 150, "Despliegue", 2, BLUEL, size=32, sub="mover a entornos: técnica", subsize=20)
    G.box(330, 220, 620, 90, "ITIL 4 las separa → feature flags", 3, GREENL, size=26)
    for i, (t, s) in enumerate([("3.0.0", "mayor"), ("2.2.0", "menor"), ("2.2.2", "emergencia")]):
        G.box(30 + i * 300, 360, 270, 140, t, 4, NAVY, '#FFFFFF', size=40, mono=True, sub=s, subsize=20)
    G.text(480, 540, "MAYOR . MENOR . PARCHE", 4, 26, 'x', BLUE)
    G.box(950, 360, 300, 240, "Paquete", 5, CARD, size=30, sub="unidades de versión\ndesde la DML", subsize=20)

def c_fases(G):
    st = ["Planificar", "Construir", "Probar", "Aprobar", "Desplegar", "Hypercare", "Cerrar"]
    for i, t in enumerate(st):
        G.box(20 + i * 180, 40, 165, 90, t, 1 if i < 5 else 2, BLUEL if i < 5 else GREENL, size=20)
        if i < 6: G.arrow(186 + i * 180, 85, 199 + i * 180, 85, 1 if i < 4 else 2, head=10)
    for i, t in enumerate(["Big bang", "Por fases", "Piloto", "En paralelo"]):
        G.box(30 + i * 310, 190, 290, 90, t, 3, CARD, size=26)
    # canario
    G.text(320, 330, "Canario", 4, 26, 'x')
    for i in range(10): G.circle(80 + i * 50, 380, 20, '', 4, AMBL if i == 0 else BLUEL)
    G.text(960, 330, "Azul-verde", 4, 26, 'x')
    G.box(760, 360, 180, 70, "azul", 4, BLUEL, size=22); G.box(980, 360, 180, 70, "verde", 4, GREENL, size=22)
    G.box(30, 480, 1230, 120, "Git · Nexus/Artifactory · Satellite · WSUS · imágenes firmadas", 5, AMBL, size=26)

# ---- parte 2
def o_auto(G):
    G.box(30, 40, 600, 220, "Automatizar", 1, NAVY, '#FFFFFF', size=40, sub="menos errores · rapidez · coherencia · 24×7", subsize=22)
    G.box(660, 40, 600, 220, "ITIL 4 · DevOps · SRE", 2, BLUEL, size=34, sub="optimizar y automatizar", subsize=22)
    G.rect(30, 300, 1230, 70, 3, GREY, 10); G.rect(30, 300, 615, 70, 3, REDL, 10)
    G.text(337, 335, "toil ≤ 50 %", 3, 26, 'x', RED); G.text(950, 335, "ingeniería", 3, 26, 'x', GREEN)
    lv = ["Scripts", "Planificador", "Configuración", "Orquestación", "Self-healing", "AIOps"]
    for i, t in enumerate(lv):
        G.box(30 + i * 207, 560 - (i + 1) * 28 - 60, 195, 60 + (i + 1) * 28, t, 4, [GREY, BLUEL, BLUEL, AMBL, GREENL, GREENL][i], size=21)

def o_batch(G):
    fields = [("min", "0"), ("hora", "2"), ("día", "*"), ("mes", "*"), ("d.sem", "1-5")]
    for i, (a, b) in enumerate(fields):
        G.box(30 + i * 130, 40, 120, 100, b, 1, NAVY, '#FFFFFF', size=34, mono=True, sub=a, subsize=18)
    G.text(720, 90, "/backup.sh", 1, 30, 'm', INK, 'lm')
    G.text(400, 170, "cron · at · systemd timers · Task Scheduler · CronJob", 1, 20, 'b', MUTE)
    G.box(30, 210, 600, 80, "Locales, sin dependencias", 2, REDL, size=24)
    # cadena
    G.box(30, 340, 180, 80, "Fichero llega", 3, AMBL, size=20)
    for i, t in enumerate(["Carga ETL", "Nómina", "Informe"]):
        G.box(270 + i * 240, 340, 190, 80, t, 3, BLUEL, size=22)
    G.arrow(215, 380, 265, 380, 3); G.arrow(465, 380, 505, 380, 3); G.arrow(705, 380, 745, 380, 3)
    G.box(980, 330, 280, 100, "Calendario · plazos", 3, CARD, size=22)
    G.box(30, 470, 760, 130, "Control-M · IBM Workload Scheduler · Automic · AutoSys", 4, NAVY, '#FFFFFF', size=24)
    G.box(820, 470, 440, 130, "Airflow (DAG)", 5, GREENL, size=30, sub="Jenkins · Rundeck · Argo", subsize=18)

def o_orq(G):
    st = ["VM", "Red", "Software", "CMDB", "Monitorización", "Aviso"]
    for i, t in enumerate(st):
        G.box(20 + i * 210, 40, 195, 90, t, 1, BLUEL, size=22)
        if i < 5: G.arrow(216 + i * 210, 85, 229 + i * 210, 85, 1, head=10)
    G.box(30, 170, 1230, 100, "Ansible · Terraform · Kubernetes · Aria · ServiceNow · CI/CD · Argo CD", 2, CARD, size=24)
    G.box(30, 310, 400, 150, "RPA", 3, AMBL, size=36, sub="imita al usuario · UiPath", subsize=20)
    G.box(450, 310, 400, 150, "SOAR", 4, REDL, size=36, sub="seguridad · playbooks", subsize=20)
    G.box(870, 310, 390, 150, "Runbook", 5, GREENL, size=36, sub="→ runbook automation", subsize=20)

def o_aiops(G):
    for i, t in enumerate(["Inventario", "Piloto", "Escalonado", "Cumplimiento"]):
        G.box(20 + i * 255, 30, 235, 80, t, 1, BLUEL, size=22)
        if i < 3: G.arrow(258 + i * 255, 70, 272 + i * 255, 70, 1, head=10)
    G.box(1050, 30, 210, 80, "op.exp.4", 1, NAVY, '#FFFFFF', size=24)
    G.box(30, 140, 400, 100, "ChatOps", 2, CARD, size=30, sub="Slack · Teams", subsize=18)
    for i in range(14):
        G.circle(80 + (i % 7) * 50, 330 + (i // 7) * 50, 14, '', 4, REDL)
    G.arrow(450, 355, 620, 355, 4, label="correlación")
    G.box(640, 310, 220, 90, "1 incidente", 4, AMBL, size=24)
    G.box(470, 140, 790, 100, "AIOps (Gartner, 2016): big data + ML", 3, NAVY, '#FFFFFF', size=26)
    G.box(900, 280, 360, 160, "anomalías · causa raíz · predicción · remediación", 4, GREENL, size=22)
    for i, t in enumerate(["Dynatrace", "Splunk ITSI", "BigPanda", "Moogsoft", "Datadog"]):
        G.box(20 + i * 250, 490, 235, 80, t, 5, CARD, size=22)

def m_eval(G):
    G.box(30, 40, 1230, 140, "Monitorización", 1, NAVY, '#FFFFFF', size=36, sub="detectar antes · ANS · cuellos de botella · capacidad · seguridad", subsize=22)
    G.box(30, 220, 1230, 120, "Evaluación del rendimiento: medir · comparar · predecir", 2, BLUEL, size=28)
    for i, (t, s) in enumerate([("Medición", "sistema real · monitores"), ("Simulación", "modelo + carga sintética"), ("Modelado analítico", "teoría de colas")]):
        G.box(30 + i * 420, 390, 390, 200, t, 3, [GREENL, AMBL, CARD][i], size=32, sub=s, subsize=22)

def m_metricas(G):
    G.line([(80, 40), (80, 380), (650, 380)], 1, INK, 3)
    import random
    xs = [100 + i * 27 for i in range(20)]; ys = [300, 290, 310, 280, 295, 305, 285, 300, 120, 290, 295, 300, 285, 310, 290, 300, 295, 80, 300, 290]
    for x, y in zip(xs, ys): G.rect(x, y, 18, 380 - y, 1, BLUEL, 3)
    G.line([(80, 140), (650, 140)], 1, RED, 3); G.text(700, 140, "p99", 1, 24, 'x', RED, 'lm')
    G.line([(80, 290), (650, 290)], 1, GREEN, 3); G.text(700, 290, "media", 1, 24, 'x', GREEN, 'lm')
    G.box(820, 40, 440, 110, "Throughput", 2, CARD, size=28, sub="TPS · IOPS · MB/s", subsize=20)
    # utilization curve
    pts = [(820 + u * 420, 560 - min(340, 25 / (1 - u + 1e-3) * 1.0)) for u in [i / 100 for i in range(0, 97)]]
    G.line([(820, 560), (1260, 560)], 3, INK, 3); G.line([(820, 560), (820, 190)], 3, INK, 3)
    G.line(pts, 3, AMBER, 5)
    G.rect(820 + 0.75 * 420, 190, 3, 370, 3, RED); G.text(1135, 215, "75 %", 3, 22, 'x', RED)
    G.text(1040, 600, "utilización →", 3, 22, 'b', MUTE); G.text(890, 230, "R", 3, 26, 'x')
    G.box(30, 450, 340, 120, "Saturación: colas", 4, AMBL, size=24, sub="load avg · swap", subsize=18)
    G.box(390, 450, 340, 120, "Errores: 5xx", 5, REDL, size=26)

def m_use(G):
    G.box(30, 40, 390, 520, "USE", 1, BLUEL, size=56, sub="Brendan Gregg\npor recurso\n\nUtilization\nSaturation\nErrors", subsize=26)
    G.box(445, 40, 390, 520, "RED", 2, AMBL, size=56, sub="Tom Wilkie\npor servicio\n\nRate\nErrors\nDuration", subsize=26)
    G.box(860, 40, 390, 520, "4 señales", 3, GREENL, size=46, sub="SRE de Google\n\nLatencia\nTráfico\nErrores\nSaturación", subsize=26)

def m_little(G):
    G.rect(300, 60, 680, 200, 1, '#EEF3F8', 20)
    for i in range(10): G.circle(380 + i * 62, 160, 22, '', 1, BLUEL)
    G.arrow(100, 160, 290, 160, 1, label="λ = 100/s"); G.arrow(990, 160, 1180, 160, 1)
    G.text(640, 90, "R = 0,2 s", 1, 24, 'x', INK)
    G.box(330, 290, 620, 100, "N = λ × R = 20", 2, NAVY, '#FFFFFF', size=40)
    G.box(30, 430, 400, 100, "U = X × S · ρ = λ/μ", 3, CARD, size=26)
    G.box(450, 430, 380, 100, "M/M/1: R = S / (1 − U)", 4, AMBL, size=24)
    G.box(850, 430, 410, 100, "Amdahl: 10 % secuencial → ≤ 10×", 5, REDL, size=22)

def m_obs(G):
    G.box(30, 40, 390, 300, "Métricas", 1, BLUEL, size=36, sub="series temporales\nalertas · tendencias", subsize=22)
    G.box(445, 40, 390, 300, "Logs", 2, AMBL, size=36, sub="eventos con marca de tiempo\nJSON", subsize=22)
    G.box(860, 40, 400, 300, "", 3, GREENL); G.text(1060, 85, "Trazas", 3, 36, 'x')
    for i, (x, w) in enumerate([(890, 340), (920, 150), (1080, 160), (1100, 100)]):
        G.rect(x, 140 + i * 45, w, 30, 3, ['#8DB4E8', '#F6C67A', '#9FD8B5', '#E7A39C'][i], 6)
    G.text(1060, 320, "spans", 3, 22, 'b', MUTE)
    G.box(30, 380, 1230, 200, "OpenTelemetry", 4, NAVY, '#FFFFFF', size=40, sub="CNCF 2019 · OpenTracing + OpenCensus · colector · OTLP", subsize=24)

def m_apm(G):
    G.box(30, 40, 600, 200, "Infraestructura", 1, BLUEL, size=32, sub="servidores · almacenamiento · red (SNMP, NetFlow) · nube", subsize=20)
    G.box(660, 40, 600, 200, "APM", 2, AMBL, size=40, sub="agentes en el código · trazas · SQL lento", subsize=20)
    for i, t in enumerate(["Dynatrace", "AppDynamics", "New Relic", "Jaeger", "Zipkin"]):
        G.box(660 + (i % 3) * 205, 260 + (i // 3) * 75, 195, 65, t, 3, CARD, size=20)
    pairs = [("Activa", "Pasiva"), ("Con agente", "Sin agente"), ("Pull", "Push")]
    for i, (a, b) in enumerate(pairs):
        y = 440 + i * 60
        G.box(30, y, 280, 50, a, 4, GREENL, size=22); G.text(345, y + 25, "vs", 4, 22, 'b', MUTE); G.box(380, y, 280, 50, b, 4, GREY, size=22)

def m_dem(G):
    G.box(30, 40, 600, 200, "RUM", 1, BLUEL, size=40, sub="usuarios reales · JavaScript", subsize=22)
    for i, t in enumerate(["LCP", "INP", "CLS"]):
        G.box(30 + i * 205, 260, 190, 90, t, 2, AMBL, size=30)
    G.text(330, 375, "Core Web Vitals (INP sustituye a FID en 2024)", 2, 18, 'b', MUTE)
    G.box(660, 40, 600, 200, "Sintética", 3, GREENL, size=40, sub="robots · 24 h · antes que el usuario", subsize=22)
    G.box(660, 260, 600, 90, "DEX · servicios de negocio", 4, CARD, size=24)
    G.box(30, 420, 1230, 160, "SIEM", 5, NAVY, '#FFFFFF', size=40, sub="recoger · normalizar · correlacionar · ENS op.exp.8 y op.mon", subsize=22)

def m_alertas(G):
    G.line([(80, 40), (80, 300), (700, 300)], 1, INK, 3)
    pts = [(80 + i * 6, 250 - 1.6 * i - 30 * math.sin(i / 5)) for i in range(100)]
    G.line(pts, 1, BLUE, 4)
    G.line([(80, 110), (700, 110)], 1, AMBER, 3); G.text(720, 110, "warning 80 %", 1, 22, 'x', '#9A6512', 'lm')
    G.line([(80, 60), (700, 60)], 1, RED, 3); G.text(720, 60, "crítico 95 %", 1, 22, 'x', RED, 'lm')
    G.box(960, 160, 300, 120, "Dinámicos", 2, GREENL, size=28, sub="líneas base", subsize=20)
    G.box(30, 340, 600, 110, "PagerDuty · Opsgenie · Alertmanager", 3, CARD, size=24, sub="guardias · escalado · incidencia automática", subsize=18)
    G.box(660, 340, 290, 110, "Switch caído", 4, REDL, size=24)
    for i in range(3): G.box(980, 330 + i * 45, 280, 38, f"equipo {i+1} (suprimida)", 4, GREY, size=16)
    G.box(30, 490, 1230, 110, "Fatiga de alertas → alertar por síntomas, no por causas", 5, AMBL, size=28)

def m_slo(G):
    G.box(30, 40, 390, 200, "SLI", 1, BLUEL, size=44, sub="% OK en < 300 ms", subsize=22)
    G.box(445, 40, 390, 200, "SLO", 2, AMBL, size=44, sub="99,9 % en 30 días", subsize=22)
    G.box(860, 40, 400, 200, "SLA", 3, REDL, size=44, sub="acuerdo · consecuencias", subsize=22)
    G.arrow(425, 140, 440, 140, 2); G.arrow(840, 140, 855, 140, 3)
    G.rect(30, 300, 1230, 80, 4, GREENL, 10); G.rect(30 + 1230 * 0.999 - 300, 300, 300, 80, 4, AMBL, 10)
    G.text(400, 340, "99,9 % fiable", 4, 26, 'x', GREEN); G.text(1100, 340, "error budget 0,1 %", 4, 22, 'x', '#9A6512')
    G.text(640, 420, "si se agota → prioriza fiabilidad", 4, 24, 'b', RED)
    G.box(30, 470, 1230, 120, "Grafana · NOC · informes", 5, NAVY, '#FFFFFF', size=30)

def m_herr(G):
    G.box(30, 40, 600, 160, "Nagios · Icinga · Zabbix", 1, BLUEL, size=30, sub="Zabbix: muy usado en la AGE · Centreon · Checkmk", subsize=20)
    G.box(660, 40, 600, 160, "LibreNMS · Cacti · MRTG · PRTG", 2, CARD, size=26, sub="orientadas a red", subsize=20)
    G.box(30, 230, 600, 180, "Prometheus", 3, AMBL, size=38, sub="pull · exporters · PromQL · Alertmanager\n+ Grafana", subsize=20)
    G.box(660, 230, 600, 180, "ELK", 4, GREENL, size=38, sub="Elasticsearch · Logstash · Kibana\nOpenSearch · Loki · Splunk · syslog", subsize=20)
    G.box(30, 440, 1230, 140, "Datadog · Dynatrace · New Relic · SCOM", 5, NAVY, '#FFFFFF', size=30)

def m_diag(G):
    for i, t in enumerate(["top", "vmstat", "iostat", "sar", "strace", "perf", "eBPF"]):
        G.box(20 + i * 180, 40, 165, 70, t, 1, NAVY, '#FFFFFF', size=24, mono=True)
    G.box(30, 140, 600, 120, "load average 1 · 5 · 15", 2, AMBL, size=28, sub="> nº de núcleos = saturación", subsize=20)
    G.box(660, 140, 600, 120, "Windows: perfmon · Sysinternals", 3, BLUEL, size=26)
    for i, t in enumerate(["JMeter", "Gatling", "k6", "Locust"]):
        G.box(30 + i * 310, 300, 290, 80, t, 4, CARD, size=26)
    G.box(30, 420, 400, 170, "SPEC", 5, GREENL, size=36, sub="CPU · virt · power", subsize=20)
    G.box(450, 420, 400, 170, "TPC", 5, GREENL, size=36, sub="C: OLTP · H / DS: decisión", subsize=20)
    G.box(870, 420, 390, 170, "LINPACK", 5, GREENL, size=32, sub="Top500 · fio · iperf", subsize=20)

def k_cap(G):
    G.rect(30, 40, 1230, 60, 1, GREY, 10)
    G.rect(30, 40, 250, 60, 1, REDL, 10); G.rect(1010, 40, 250, 60, 1, AMBL, 10)
    G.text(155, 70, "infra", 1, 22, 'x', RED); G.text(1135, 70, "sobre", 1, 22, 'x', '#9A6512'); G.text(640, 70, "equilibrio coste / capacidad", 1, 22, 'x', GREEN)
    lv = [("Negocio", "planes → requisitos", 2, AMBL), ("Servicio", "rendimiento en producción · ANS", 3, BLUEL), ("Componentes", "CPU · memoria · disco · red · licencias", 4, GREENL)]
    for i, (t, s, g, f) in enumerate(lv):
        G.box(100 + i * 80, 140 + i * 120, 1080 - i * 160, 100, t + " · " + s, g, f, size=26)
    G.box(30, 520, 600, 80, "op.pl.4 dimensionamiento", 5, NAVY, '#FFFFFF', size=24)
    G.box(660, 520, 600, 80, "mp.s.4 denegación de servicio", 5, NAVY, '#FFFFFF', size=24)

def k_act(G):
    st = ["Monitorizar", "Analizar", "Ajustar", "Implantar"]
    for i, t in enumerate(st):
        G.box(30 + i * 320, 40, 290, 100, t, 1, BLUEL, size=28)
        if i < 3: G.arrow(325 + i * 320, 90, 345 + i * 320, 90, 1)
    G.box(30, 180, 600, 130, "Gestión de la demanda", 2, AMBL, size=28, sub="lotes de noche · cuotas · cita previa", subsize=20)
    G.box(660, 180, 600, 130, "Modelado y dimensionamiento", 3, CARD, size=26)
    G.box(30, 350, 400, 230, "CMIS", 4, NAVY, '#FFFFFF', size=40, sub="negocio · servicio\ncomponentes · costes", subsize=20)
    G.arrow(435, 465, 535, 465, 5)
    G.box(540, 350, 720, 230, "Plan de capacidad (anual)", 5, GREENL, size=32, sub="uso actual · previsiones · opciones y costes\nrecomendaciones · presupuesto", subsize=22)

def k_tec(G):
    G.line([(60, 40), (60, 330), (620, 330)], 1, INK, 3)
    pts = [(60 + i * 20, 300 - i * 7 - 6 * math.sin(i)) for i in range(20)]
    for p in pts: G.circle(p[0], p[1], 6, '', 1, BLUE)
    G.line([(60, 300), (600, 300 - 27 * 7)], 1, AMBER, 3)
    G.line([(60, 110), (620, 110)], 1, RED, 2); G.text(620, 90, "límite", 1, 20, 'b', RED, 'rm')
    G.text(340, 365, "tendencia: futuro = pasado", 1, 20, 'b', MUTE)
    rows = [("Analítico (colas)", "rápido · simplifica", 2, BLUEL), ("Simulación", "más precisa · cara", 3, AMBL), ("Benchmarks / carga", "lo más preciso · lo más caro", 4, REDL), ("Fabricante · regla · what-if", "", 5, CARD)]
    for i, (t, s, g, f) in enumerate(rows):
        G.box(700, 30 + i * 140, 560, 120, t, g, f, size=28, sub=s, subsize=20)
    G.arrow(660, 40, 660, 560, 4); G.text(640, 590, "precisión y coste ↑", 4, 20, 'b', MUTE)

def k_escala(G):
    G.box(40, 60, 240, 360, "", 1, GREY); G.box(60, 200, 200, 200, "srv", 1, BLUEL, size=24); G.text(160, 120, "scale up", 1, 26, 'x')
    G.text(160, 450, "límite · SPOF", 1, 20, 'b', RED)
    G.box(380, 60, 240, 80, "Balanceador", 2, NAVY, '#FFFFFF', size=22)
    for i in range(4):
        G.box(340 + i * 85, 280, 75, 120, "srv", 2, GREENL, size=18); G.arrow(500, 145, 378 + i * 85, 275, 2, head=10)
    G.text(500, 450, "scale out · sin estado", 2, 20, 'b', MUTE)
    G.box(700, 60, 560, 150, "Nube: elasticidad · HPA · bursting", 3, AMBL, size=26)
    G.box(700, 240, 560, 200, "Adquisición", 4, CARD, size=28, sub="justo a tiempo · margen 20-30 %\nlead · lag · match", subsize=22)
    G.box(30, 490, 1230, 110, "FinOps: informar · optimizar · operar · rightsizing · reservas · spot", 5, GREENL, size=26)

DIAG = {
 'Qué es la gestión de la configuración': c_que, 'Elementos de configuración (CI)': c_ci, 'La CMDB y el CMS': c_cmdb, 'Descubrimiento y herramientas': c_disc,
 'Actividades de la gestión de la configuración': c_act, 'Líneas base, indicadores y ENS': c_base, 'Configuración como código': c_iac,
 'Ansible, Puppet, Chef y Salt': c_tools, 'Configuración de equipos de red': c_red, 'Qué es un cambio': c_cambio, 'Tipos de cambios': c_tipos,
 'Proceso de un cambio normal (I)': c_proc1, 'Proceso de un cambio normal (II)': c_proc2, 'Cambios, ENS e indicadores': c_ind,
 'Versiones y despliegues': c_vers, 'Fases y estrategias de despliegue': c_fases,
 'Operación y automatización': o_auto, 'Procesos por lotes y planificadores': o_batch, 'Orquestación y runbooks': o_orq, 'Parches, ChatOps y AIOps': o_aiops,
 'Monitorización y evaluación del rendimiento': m_eval, 'Métricas de rendimiento': m_metricas, 'USE, RED y señales doradas': m_use,
 'Little, utilización y Amdahl': m_little, 'Observabilidad': m_obs, 'Infraestructura y APM': m_apm, 'Experiencia de usuario y SIEM': m_dem,
 'Umbrales y alertas': m_alertas, 'SLI, SLO, SLA y presupuesto de errores': m_slo, 'Herramientas de monitorización': m_herr,
 'Diagnóstico y benchmarks': m_diag, 'Gestión de la capacidad': k_cap, 'Actividades y plan de capacidad': k_act, 'Técnicas de predicción': k_tec,
 'Escalado y estrategias': k_escala,
}
