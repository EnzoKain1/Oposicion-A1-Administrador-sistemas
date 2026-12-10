# Guion del tema IV.4: Configuración, cambios, operación, monitorización y capacidad
TCODE = 'IV.4'; TL1 = 'Configuración, cambios,'; TL2 = 'monitorización y capacidad'
P1 = []; P2 = []
def sc(L, sec, title, intro, items): L.append(dict(sec=sec, title=title, intro=intro, items=items))

# ======================= PARTE 1 =======================
sc(P1, "Tema IV.4", "Configuración, cambios y operación",
   "Hola. Vamos con el tema cuatro del bloque cuatro, que reúne varias prácticas de la gestión de servicios: configuración, cambios y versiones, operación automática, monitorización y capacidad. Lo he dividido en dos vídeos.",
   [("Parte 1: gestión de la configuración, cambios y versiones", "En esta primera parte veremos la gestión de la configuración con la CMDB, la configuración automatizada con herramientas como Ansible, y el control de cambios y de versiones."),
    ("Parte 2: operación automática, monitorización y capacidad", "En la segunda, la operación automática, la evaluación y monitorización del rendimiento, y la gestión de la capacidad.")])

sc(P1, "1.1 Configuración", "Qué es la gestión de la configuración",
   "En ITIL cuatro, la práctica de gestión de la configuración del servicio garantiza que hay información precisa y fiable sobre la configuración de los servicios y de los elementos que los soportan, cuándo y dónde se necesita, incluidas sus relaciones.",
   [("Modelo lógico actualizado de la infraestructura y los servicios", "Su objetivo es mantener un modelo lógico actualizado de la infraestructura y los servicios de TI."),
    ("Identificar, controlar, registrar, informar y verificar", "Para ello identifica, controla, registra, informa y verifica los elementos de configuración."),
    ("Da información a incidencias, problemas y cambios (análisis de impacto)", "Y da información a las demás prácticas: a incidencias, qué está afectado; a problemas; y sobre todo a cambios, con el análisis de impacto: qué se verá afectado si se modifica un elemento."),
    ("Solo elementos autorizados y cambios controlados", "Garantiza además que solo se usan elementos autorizados y que los cambios están controlados.")])

sc(P1, "1.1 Configuración", "Elementos de configuración (CI)",
   "El elemento de configuración, ce i, es cualquier componente que hay que gestionar para prestar un servicio de TI y que está bajo control de la gestión de la configuración.",
   [("Hardware, software, servicios, documentación, ubicaciones, nube", "Pueden ser hardware, software y licencias, servicios, documentación como manuales o ANS, ubicaciones como edificios y bastidores, recursos virtuales y de la nube, y certificados."),
    ("Identificador único, tipo y atributos", "Cada ce i tiene un identificador único, un tipo o clase, y atributos: nombre, versión, número de serie, ubicación, propietario y estado, de planificado a retirado."),
    ("Relaciones: se ejecuta en, conectado a, depende de", "Y relaciones con otros ce i: la aplicación de nómina se ejecuta en el servidor X, el servidor X está conectado al conmutador Y, la sede electrónica depende de la base de datos Z."),
    ("ITAM (valor financiero, SAM) ≠ configuración (relaciones técnicas)", "Distingue activo de ce i. La gestión de activos, ITAM, mira el valor financiero, contractual y el ciclo de vida, incluidas las licencias con SAM, y su norma es la ISO IEC diecinueve mil setecientos setenta. La configuración mira la configuración técnica y las relaciones."),
    ("Un ratón: activo, no CI · un ANS: CI, no activo", "Un activo puede ser ce i y viceversa, pero no siempre: un ratón es un activo pero no suele ser ce i; un ANS es un ce i pero no un activo.")])

sc(P1, "1.2 CMDB", "La CMDB y el CMS",
   "La base de datos de gestión de la configuración, CMDB, es el núcleo de esta práctica.",
   [("CMDB: registros de CI con atributos y relaciones (puede ser federada)", "La CMDB almacena los registros de los ce i a lo largo de su ciclo de vida, con atributos y relaciones. Puede ser una sola base o un conjunto de bases federadas."),
    ("CMS: herramientas + varias CMDB + fuentes (directorio, nube, monitorización)", "El sistema de gestión de la configuración, ce eme ese, de ITIL tres, es el conjunto de herramientas e información que integra varias CMDB y otras fuentes, como el inventario, el directorio activo, la nube o la monitorización, y presenta mapas de dependencias."),
    ("DML: versiones autorizadas del software", "La biblioteca de medios definitiva, de eme ele, es el repositorio seguro con las versiones autorizadas y aprobadas de todo el software, del que se sacan las versiones para desplegar."),
    ("Modelo de datos: clases, relaciones, granularidad · CIM (DMTF), CMDBf", "El modelo de datos define clases de ce i y tipos de relación, con la granularidad adecuada: ni tan detallada que no se pueda mantener ni tan general que no sirva. Estándares: el modelo CIM de la DMTF y CMDBf para federar CMDB."),
    ("Mapa del servicio: análisis de impacto y de causas", "Y el mapa del servicio representa los ce i que componen un servicio de negocio y sus dependencias, para el análisis de impacto y de causas.")])

sc(P1, "1.2 CMDB", "Descubrimiento y herramientas",
   "El gran reto de una CMDB es mantenerla al día.",
   [("Discovery: agentes, SNMP, WMI, SSH, API de hipervisores y nube", "El descubrimiento automático explora la red con agentes, SNMP, WMI, SSH o las API de hipervisores y nube para identificar ce i, atributos y relaciones."),
    ("Mapeo de dependencias y reconciliación con la CMDB", "Mapea las dependencias entre aplicaciones analizando las conexiones de red, y reconcilia lo descubierto con la CMDB."),
    ("CMDB desactualizada = pierde confianza y utilidad", "La principal dificultad es mantenerla exacta: una CMDB desactualizada pierde la confianza de los usuarios y su utilidad."),
    ("ServiceNow · BMC Helix · Jira Assets · GLPI · iTop · i-doit · NetBox", "Herramientas: la CMDB de ServiceNow, con Discovery y Service Mapping, BMC Helix, Ivanti o Jira con Assets; de código abierto, GLPI con su agente, iTop, i doit, NetBox para red y CPD, y Ralph; e inventario con Lansweeper u OCS Inventory.")])

sc(P1, "1.3 Actividades", "Actividades de la gestión de la configuración",
   "Las actividades clásicas, de ITIL tres y del estándar IEEE ochocientos veintiocho, son cinco.",
   [("1. Planificación: política, alcance, responsables, modelo", "Uno, planificación: política, alcance, responsabilidades, con el gestor de la configuración y los propietarios de los ce i, procedimientos, herramientas y modelo de datos."),
    ("2. Identificación: qué CI, tipos, nomenclatura · líneas base", "Dos, identificación: qué elementos se gestionan como ce i, con tipos, atributos, nomenclatura y relaciones, y las líneas base."),
    ("3. Control: solo cambios autorizados vía gestión de cambios", "Tres, control: solo se añaden, modifican o eliminan ce i autorizados, a través de la gestión de cambios, y todo se registra."),
    ("4. Contabilidad del estado: historial de cada CI", "Cuatro, contabilidad del estado, status accounting: registro de los datos actuales e históricos de cada ce i a lo largo de su vida."),
    ("5. Verificación y auditoría: CMDB vs realidad", "Cinco, verificación y auditoría: comprobar que la CMDB coincide con la realidad, con auditorías físicas y funcionales y comparando con el descubrimiento, y corregir discrepancias.")])

sc(P1, "1.3 Actividades", "Líneas base, indicadores y ENS",
   "Algunos conceptos asociados.",
   [("Línea base: configuración aprobada formalmente en un momento", "La línea base, baseline, es la configuración de un servicio o infraestructura revisada y aprobada formalmente en un momento dado."),
    ("Referencia para cambios y punto de restauración", "Sirve de referencia para los cambios posteriores y de punto de restauración si un cambio falla; por ejemplo, la configuración estándar aprobada de un servidor."),
    ("Indicadores: exactitud, cambios no autorizados, cobertura", "Indicadores: exactitud de la CMDB en auditoría, cambios no autorizados detectados, incidencias y cambios vinculados a ce i, y cobertura."),
    ("ENS: op.exp.1 inventario · op.exp.2 y 3 configuración de seguridad · op.exp.5 cambios", "Y el ENS: op exp uno, inventario de activos con su responsable; op exp dos, configuración de seguridad; op exp tres, gestión de la configuración de seguridad, con línea base y detección de cambios no autorizados; y op exp cinco, gestión de cambios.")])

sc(P1, "1.4 Config. automatizada", "Configuración como código",
   "En DevOps y administración de sistemas, gestión de la configuración también significa automatizar el establecimiento y mantenimiento de la configuración deseada de los sistemas.",
   [("Configuración como código, versionada en Git", "Principio uno: configuración como código: la configuración deseada se describe en ficheros versionados en Git, revisados y probados como el software."),
    ("Declarativo: se describe el estado deseado", "Dos: enfoque declarativo: se describe el estado deseado y la herramienta hace lo necesario para alcanzarlo."),
    ("Idempotencia: aplicar N veces = mismo resultado", "Tres: idempotencia: aplicar la misma configuración varias veces produce el mismo resultado, porque solo cambia lo que difiere."),
    ("Deriva de la configuración (drift): cambios manuales", "Cuatro: detectar y corregir la deriva de la configuración, configuration drift: las diferencias que aparecen con el tiempo entre lo real y lo deseado por cambios manuales."),
    ("Infraestructura inmutable: sustituir, no modificar", "Y cinco: infraestructura inmutable: en vez de modificar servidores en producción, se sustituyen por otros nuevos construidos desde una imagen actualizada.")])

sc(P1, "1.4 Config. automatizada", "Ansible, Puppet, Chef y Salt",
   "Las herramientas de gestión de la configuración son pregunta frecuente.",
   [("Ansible (2012): sin agente, SSH/WinRM, playbooks YAML", "Ansible, de Red Hat, dos mil doce: sin agente, se conecta por SSH a Linux y por WinRM o SSH a Windows. Usa playbooks en YAML con tareas que llaman a módulos, un inventario de equipos, roles reutilizables y Ansible Galaxy. Su plataforma es Ansible Automation Platform, antes Tower, con la versión libre AWX."),
    ("Puppet (2005): agente, lenguaje declarativo propio, Puppet Server", "Puppet, dos mil cinco: con agente, lenguaje declarativo propio y modelo cliente servidor con el Puppet Server, manifiestos y módulos."),
    ("Chef (2009): agente, recipes y cookbooks en Ruby", "Chef, dos mil nueve: con agente, recetas y cookbooks en Ruby."),
    ("Salt · CFEngine (pionero, 1993) · PowerShell DSC · GPO", "Salt, con o sin agente y con bus de eventos; CFEngine, el pionero de mil novecientos noventa y tres; PowerShell DSC para Windows; y las directivas de grupo de Active Directory."),
    ("Push (Ansible) vs pull (Puppet, Chef: corrigen la deriva)", "Dos modelos: de envío, push, donde el servidor envía la configuración al ejecutarse, como Ansible; y de extracción, pull, donde los agentes consultan periódicamente y corrigen la deriva solos, como Puppet y Chef. Para aprovisionar infraestructura: Terraform u OpenTofu, CloudFormation, Bicep y Pulumi.")])

sc(P1, "1.4 Config. automatizada", "Configuración de equipos de red",
   "Y en los equipos de red.",
   [("Copias y versiones de configuración: Oxidized, RANCID", "Copias de seguridad y control de versiones de las configuraciones con Oxidized o RANCID."),
    ("Automatización: Ansible, NAPALM, Nornir", "Automatización con Ansible, NAPALM o Nornir."),
    ("API: NETCONF, RESTCONF, gNMI · controladoras SDN", "Mediante las API de los equipos, NETCONF, RESTCONF y gNMI, o las controladoras SDN."),
    ("Cumplimiento frente a la configuración de referencia", "Y verificación del cumplimiento frente a las configuraciones de referencia.")])

sc(P1, "2.1 Cambios", "Qué es un cambio",
   "Pasamos al control de cambios. En ITIL cuatro, un cambio es la adición, modificación o eliminación de cualquier elemento que pueda afectar directa o indirectamente a los servicios.",
   [("Ej.: servidor, parche, regla de cortafuegos, documentación", "Por ejemplo: instalar un servidor, actualizar un sistema o aplicación, aplicar un parche, modificar una regla del cortafuegos o cambiar un proceso o la documentación."),
    ("ITIL 4: habilitación del cambio (change enablement)", "La práctica en ITIL cuatro se llama habilitación del cambio, change enablement; antes control de cambios y, en ITIL tres, gestión de cambios."),
    ("Maximizar cambios exitosos: riesgos, autorización, calendario", "Su objetivo es maximizar los cambios exitosos, evaluando los riesgos, autorizando los cambios y gestionando el calendario."),
    ("Equilibrio entre necesidad de cambio y estabilidad", "Busca el equilibrio entre la necesidad de cambiar y la estabilidad: buena parte de las incidencias graves vienen de cambios mal gestionados.")])

sc(P1, "2.1 Cambios", "Tipos de cambios",
   "Los tres tipos de cambios de ITIL son pregunta casi segura.",
   [("Estándar: bajo riesgo, frecuente, preautorizado", "Estándar: de bajo riesgo, frecuentes, conocidos, documentados y preautorizados con un modelo de cambio, así que no necesitan autorización cada vez."),
    ("Ej.: alta de usuario, software del catálogo, parches mensuales", "Ejemplos: alta de un usuario, instalar software del catálogo, ampliar memoria de una máquina virtual dentro de límites o los parches mensuales de los puestos. Suelen tramitarse como peticiones y se automatizan."),
    ("Normal: planificar, evaluar, autorizar según riesgo", "Normal: hay que planificarlo, evaluarlo y autorizarlo con el proceso completo. La autoridad de cambio depende del riesgo: un responsable técnico para bajo riesgo, un comité o la dirección para alto. Pueden ser menores, significativos o mayores."),
    ("Emergencia: lo antes posible, ECAB, documentación posterior", "De emergencia: hay que implantarlo lo antes posible, por ejemplo para resolver una incidencia grave o un parche crítico de una vulnerabilidad explotada. Procedimiento acelerado con un grupo reducido, el comité de emergencia, e cab, documentación completa después y revisión."),
    ("Muchos de emergencia = mala planificación", "Deben ser excepcionales: muchos cambios de emergencia indican mala planificación.")])

sc(P1, "2.1 Cambios", "Proceso de un cambio normal (I)",
   "El proceso de un cambio normal tiene ocho pasos. Los cuatro primeros.",
   [("1. RFC: descripción, justificación, CI afectados, urgencia", "Uno, solicitud de cambio, RFC: petición formal con descripción, justificación, ce i afectados, solicitante y urgencia, registrada en la herramienta."),
    ("2. Revisión y filtrado", "Dos, revisión y filtrado: se comprueba que está completa y es viable, y se rechazan las incompletas o injustificadas."),
    ("3. Evaluación: impacto (CMDB), riesgo, recursos, beneficios", "Tres, evaluación: análisis de impacto sobre servicios, usuarios, seguridad y capacidad, usando la CMDB; riesgos, recursos, costes y beneficios; y clasificación por riesgo y prioridad."),
    ("Las 7 R: Raised, Reason, Return, Risks, Resources, Responsible, Relationship", "Las siete erres de ITIL tres: quién lo solicitó, la razón, el retorno, los riesgos, los recursos, el responsable y la relación con otros cambios."),
    ("4. Autorización por la autoridad de cambio · CAB asesora", "Cuatro, autorización por la autoridad de cambio. En los importantes se apoya en el comité asesor de cambios, cab, con representantes de TI, del negocio y proveedores, que asesora en la evaluación y la programación. ITIL cuatro promueve descentralizar y automatizar las autorizaciones, por ejemplo con revisiones entre pares y pruebas en los pipelines.")])

sc(P1, "2.1 Cambios", "Proceso de un cambio normal (II)",
   "Los cuatro pasos siguientes.",
   [("5. Calendario (FSC) · ventana · congelación (change freeze)", "Cinco, planificación: se incluye en el calendario de cambios, efe ese ce, en una ventana de mantenimiento, evitando los periodos de congelación, change freeze, como cierres de ejercicio o fines de plazo, y se comunica a los usuarios."),
    ("6. Construcción y pruebas · plan de implantación · plan de marcha atrás", "Seis, construcción y pruebas en desarrollo y preproducción, con el plan de implantación y el plan de marcha atrás, back out o rollback, con copias e instantáneas previas y criterios de decisión."),
    ("7. Implantación y verificación (o marcha atrás)", "Siete, implantación en producción según el plan y verificación con pruebas y monitorización reforzada; si falla, se aplica la marcha atrás."),
    ("8. Revisión posterior (PIR) · actualizar CMDB · cierre", "Ocho, revisión posterior a la implantación, pe i erre: ¿se logró el objetivo, hubo efectos no deseados? Se actualiza la CMDB y se cierra.")])

sc(P1, "2.1 Cambios", "Cambios, ENS e indicadores",
   "Relaciones e indicadores de la gestión de cambios.",
   [("Configuración, versiones, incidencias, problemas, seguridad", "Se relaciona con la configuración, para el impacto y la actualización de la CMDB; con versiones y despliegues; con incidencias y problemas; y con la seguridad."),
    ("ENS op.exp.5: aprobación, pruebas fuera de producción, reversibilidad", "El ENS, op exp cinco, exige control continuo de los cambios, análisis de su impacto en la seguridad, aprobación previa, planificación para minimizar la indisponibilidad, pruebas fuera de producción, reversibilidad y documentación actualizada."),
    ("Tasa de fallos en los cambios (métrica DORA)", "Indicadores: cambios por tipo, porcentaje de éxito y la tasa de fallos en los cambios, una de las métricas DORA, marchas atrás e incidencias causadas por cambios."),
    ("Emergencia y no autorizados · lead time · % de estándar", "Y cambios de emergencia y no autorizados, el tiempo de tramitación o lead time, y el porcentaje de cambios estándar automatizados.")])

sc(P1, "2.2 Versiones", "Versiones y despliegues",
   "Una versión, release, es un conjunto de elementos de configuración nuevos o modificados que se ponen a disposición para su uso.",
   [("Gestión de versiones: poner a disposición (negocio)", "La gestión de versiones pone a disposición los servicios y funcionalidades nuevos o modificados: es una decisión de negocio."),
    ("Gestión de despliegues: mover a los entornos (técnica)", "La gestión de despliegues traslada los componentes a los entornos de producción o pruebas: es una actividad técnica."),
    ("ITIL 4 las separa → feature flags", "ITIL cuatro las separa, lo que permite desplegar código con funcionalidades desactivadas mediante conmutadores, feature flags, y liberarlas después."),
    ("Mayor · menor · de emergencia · MAYOR.MENOR.PARCHE", "Tipos de versión: mayor, con nuevas funcionalidades importantes, de la dos a la tres; menor, mejoras y correcciones, de la dos punto uno a la dos punto dos; y de emergencia, correcciones urgentes. Numeración por versionado semántico: mayor, menor y parche."),
    ("Unidad de versión · paquete de versión · DML", "La unidad de versión es la parte que se publica junta; el paquete de versión agrupa las unidades que se construyen, prueban y despliegan juntas. Y siempre se construye desde los componentes autorizados de la DML.")])

sc(P1, "2.2 Versiones", "Fases y estrategias de despliegue",
   "Las fases y estrategias de despliegue.",
   [("Planificar → construir → probar → aprobar → desplegar", "Fases: planificación, construcción del paquete, pruebas funcionales, de integración, de rendimiento y de aceptación, aprobación mediante el cambio, y despliegue con comunicación y formación."),
    ("Soporte inicial (early life support, hypercare) → cierre", "Después, verificación y soporte inicial reforzado, early life support o hypercare, y revisión y cierre."),
    ("Big bang · por fases · piloto · en paralelo", "Estrategias clásicas: big bang, todos a la vez; por fases, por grupos o sedes; piloto; y en paralelo."),
    ("Rolling · azul-verde · canario · CI/CD", "Técnicas modernas: despliegue progresivo o rolling, azul verde, canario y conmutadores de funcionalidad, automatizados con integración y entrega continuas, CI CD."),
    ("Git · Nexus/Artifactory · Satellite, WSUS · imágenes firmadas", "Y el control de versiones con Git o Subversion, repositorios de artefactos como Nexus o Artifactory, repositorios de paquetes como Red Hat Satellite o WSUS, e imágenes de máquinas y contenedores con etiquetas inmutables y firmadas.")])

sc(P1, "Fin de la parte 1", "Repaso de la primera parte",
   "Repasamos lo esencial.",
   [("CI · CMDB (núcleo) · CMS · DML · línea base", "El ce i, la CMDB como núcleo, el ce eme ese que integra fuentes, la DML con el software autorizado y la línea base aprobada."),
    ("Planificación · identificación · control · contabilidad · verificación", "Las cinco actividades: planificación, identificación, control, contabilidad del estado y verificación."),
    ("Declarativo · idempotente · drift · Ansible sin agente (push)", "Configuración como código: declarativa, idempotente, contra la deriva. Ansible sin agente y push; Puppet y Chef con agente y pull."),
    ("Estándar (preautorizado) · normal (CAB) · emergencia (ECAB)", "Cambios estándar preautorizados, normales con la autoridad de cambio y el cab, y de emergencia con el e cab."),
    ("RFC → evaluar → autorizar → FSC → marcha atrás → PIR", "Y el flujo: RFC, evaluación, autorización, calendario, plan de marcha atrás y revisión posterior. Nos vemos en la segunda parte.")])

# ======================= PARTE 2 =======================
sc(P2, "Tema IV.4 · Parte 2", "Operación, monitorización y capacidad",
   "Bienvenido a la segunda parte del tema cuatro del bloque cuatro.",
   [("3. Operación automática", "Empezamos con las técnicas y herramientas de operación automática."),
    ("4-5. Monitorización del rendimiento y gestión de la capacidad", "Seguimos con la evaluación y monitorización del rendimiento, y terminamos con la gestión de la capacidad.")])

sc(P2, "3.1 Operación", "Operación y automatización",
   "La operación de los sistemas son las actividades rutinarias para mantenerlos funcionando: supervisión, procesos por lotes, copias, arranques y paradas, parches, rotación de registros y atención a alarmas.",
   [("Automatizar: menos errores, más rapidez, coherencia, 24×7", "Automatizar sustituye tareas manuales y repetitivas para reducir errores humanos, ganar rapidez y coherencia, liberar al personal y operar veinticuatro por siete con menos gente."),
    ("ITIL 4: optimizar y automatizar · base de DevOps y SRE", "Es un principio de ITIL cuatro, optimizar y automatizar, y la base de DevOps y de SRE."),
    ("SRE: toil (manual, repetitivo, automatizable) ≤ 50 %", "En SRE, la ingeniería de fiabilidad de Google, se llama toil al trabajo manual, repetitivo, automatizable y sin valor duradero. Google propone que no supere el cincuenta por ciento del tiempo de los ingenieros."),
    ("Scripts → planificadores → orquestación → self-healing → AIOps", "Niveles: scripts y tareas programadas, planificadores corporativos, gestión de la configuración, orquestación, automatización de runbooks, autorreparación o self healing, y AIOps.")])

sc(P2, "3.2 Lotes", "Procesos por lotes y planificadores",
   "Los procesos por lotes, batch, se ejecutan sin interacción, normalmente programados de noche: nóminas, facturación, cargas ETL, informes, intercambios de ficheros, copias o cierres contables.",
   [("cron (min hora día mes día-semana) · at · systemd timers · Task Scheduler", "Programadores del sistema: cron y anacron en Linux, con el formato minuto, hora, día del mes, mes y día de la semana; at para una ejecución única; los temporizadores de systemd; el Programador de tareas de Windows; y los CronJobs de Kubernetes."),
    ("Limitación: locales, sin dependencias entre sistemas", "Su limitación: son locales, sin dependencias entre trabajos de distintos sistemas ni supervisión central."),
    ("Workload automation: cadenas, dependencias, calendarios, plazos", "Los planificadores corporativos, workload automation, planifican y supervisan trabajos en múltiples plataformas, con cadenas y dependencias, condiciones como la llegada de un fichero, calendarios con festivos, reintentos, alertas de plazos y consola gráfica."),
    ("Control-M (BMC) · IBM Workload Scheduler · Automic · AutoSys", "Ejemplos: BMC Control M, muy extendido, IBM Workload Scheduler, antes Tivoli, Broadcom Automic y AutoSys, Stonebranch y Redwood."),
    ("Libres: Jenkins, Rundeck · datos: Airflow (DAG en Python)", "De código abierto: Jenkins y Rundeck; y para datos, Apache Airflow, con flujos definidos en Python como grafos acíclicos dirigidos, DAG, además de Dagster, Prefect y Argo Workflows.")])

sc(P2, "3.3 Orquestación", "Orquestación y runbooks",
   "La orquestación coordina automáticamente muchas tareas y sistemas en un flujo de extremo a extremo, frente a la automatización de una tarea suelta.",
   [("Ej.: aprovisionar un servicio: VM, red, software, CMDB, monitorización", "Ejemplo: aprovisionar un servicio completo: crear las máquinas, configurar red y almacenamiento, instalar el software, registrar los ce i en la CMDB, configurar monitorización y copias, y avisar al solicitante."),
    ("Terraform · Kubernetes · Aria · SC Orchestrator · ServiceNow · CI/CD · GitOps", "Herramientas: Ansible, Terraform, Kubernetes y OpenShift, VMware Aria Automation, System Center Orchestrator, Azure Automation, los flujos de ServiceNow, los pipelines de CI CD y GitOps con Argo CD o Flux."),
    ("RPA: robots que imitan al usuario (UiPath, Power Automate)", "La automatización robótica de procesos, RPA, usa robots de software que imitan al usuario en las interfaces: UiPath, Power Automate o Automation Anywhere. Útil para aplicaciones sin API."),
    ("SOAR: respuesta a incidentes de seguridad con playbooks", "Las plataformas SOAR automatizan la respuesta a incidentes de seguridad mediante playbooks."),
    ("Runbooks → runbook automation", "Y los runbooks o libros de ejecución, procedimientos documentados de tareas habituales, que con la automatización de runbooks se ejecutan solos bajo demanda o ante eventos.")])

sc(P2, "3.3 Orquestación", "Parches, ChatOps y AIOps",
   "Más automatización.",
   [("Parches: inventario → piloto → escalonado → cumplimiento · ENS op.exp.4", "La gestión automatizada de parches inventaría los pendientes, los prueba en grupos piloto, los despliega de forma escalonada en ventanas y mide el cumplimiento: WSUS, Configuration Manager, Intune y Windows Autopatch, Red Hat Satellite o Landscape. Es la medida op exp cuatro del ENS."),
    ("ChatOps: alertas y acciones desde Slack o Teams", "ChatOps integra la operación con la mensajería de equipo, Slack o Teams, para recibir alertas y ejecutar acciones por comandos, con trazabilidad."),
    ("AIOps (Gartner, 2016): big data + aprendizaje automático", "AIOps, término de Gartner de dos mil dieciséis, aplica big data y aprendizaje automático a métricas, registros, eventos, trazas, incidencias y topología."),
    ("Correlación y reducción de ruido · anomalías · causa raíz · predicción", "Capacidades: correlación y reducción del ruido de eventos, detección de anomalías con líneas base dinámicas, causa raíz automática por topología, predicción de capacidad y remediación automática."),
    ("Dynatrace (Davis) · Splunk ITSI · BigPanda · Moogsoft", "Herramientas: Dynatrace con Davis, Splunk ITSI, Moogsoft, BigPanda, ServiceNow ITOM y Datadog Watchdog.")])

sc(P2, "4.1 Rendimiento", "Monitorización y evaluación del rendimiento",
   "La monitorización observa y mide continuamente el estado, la disponibilidad y el rendimiento, detecta anomalías y genera alertas. En ITIL cuatro es la práctica de monitorización y gestión de eventos.",
   [("Detectar antes que el usuario · ANS · cuellos de botella · capacidad", "Objetivos: detectar fallos antes de que afecten a los usuarios, diagnosticar, verificar los ANS, encontrar cuellos de botella, planificar la capacidad y detectar incidentes de seguridad."),
    ("Evaluación del rendimiento: medir, comparar, predecir", "La evaluación del rendimiento analiza cuantitativamente el comportamiento para medirlo, compararlo con requisitos, encontrar cuellos de botella y predecir el efecto de cambios de carga."),
    ("Técnicas: medición · simulación · modelado analítico (colas)", "Tres técnicas: medición sobre el sistema real con monitores; simulación con un modelo y cargas sintéticas; y modelado analítico, como la teoría de colas.")])

sc(P2, "4.1 Rendimiento", "Métricas de rendimiento",
   "Las métricas básicas de rendimiento.",
   [("Tiempo de respuesta: percentiles p95, p99 mejor que la media", "Tiempo de respuesta o latencia: desde la petición hasta la respuesta completa. Mejor con percentiles, p noventa y cinco o p noventa y nueve, que reflejan la experiencia mejor que la media, distorsionada por los extremos."),
    ("Throughput: trabajo por unidad de tiempo (TPS, IOPS, MB/s)", "Productividad o throughput: trabajo por unidad de tiempo, como transacciones por segundo, IOPS o megas por segundo."),
    ("Utilización: % ocupado · no superar 70-80 % sostenido", "Utilización: porcentaje del tiempo que un recurso está ocupado. Por la teoría de colas, el tiempo de respuesta se dispara al acercarse al cien por cien, por eso se recomienda no superar el setenta u ochenta por ciento sostenido."),
    ("Saturación: colas (load average, swap, paquetes descartados)", "Saturación: más trabajo del que se puede atender, visible en las colas: la cola de CPU o load average, la cola de discos, el uso de swap o paquetes descartados."),
    ("Errores · escalabilidad · eficiencia · capacidad", "Y errores, como los códigos HTTP quinientos, además de escalabilidad, eficiencia y capacidad.")])

sc(P2, "4.1 Rendimiento", "USE, RED y señales doradas",
   "Tres métodos de análisis que se preguntan mucho.",
   [("USE (Brendan Gregg): Utilization, Saturation, Errors · por recurso", "El método USE, de Brendan Gregg: para cada recurso, CPU, memoria, disco o red, comprobar utilización, saturación y errores. Orientado a la infraestructura."),
    ("RED (Tom Wilkie): Rate, Errors, Duration · por servicio", "El método RED, de Tom Wilkie: para cada servicio, sobre todo microservicios, medir la tasa de peticiones, los errores y la duración. Orientado a servicios."),
    ("4 señales doradas (SRE Google): latencia, tráfico, errores, saturación", "Y las cuatro señales doradas del libro de SRE de Google: latencia, tráfico, errores y saturación.")])

sc(P2, "4.1 Rendimiento", "Little, utilización y Amdahl",
   "Tres leyes de la teoría de colas y del rendimiento.",
   [("Little: N = λ × R", "La ley de Little: el número medio de peticiones en el sistema es la tasa de llegada por el tiempo medio de respuesta: ene igual a lambda por erre."),
    ("100 pet/s × 0,2 s = 20 en el sistema", "Ejemplo: si llegan cien peticiones por segundo y cada una tarda cero coma dos segundos, hay de media veinte en el sistema."),
    ("Utilización: U = X × S · ρ = λ/μ", "Ley de la utilización: la utilización es el throughput por el tiempo de servicio. O, en colas, rho igual a lambda entre mu."),
    ("M/M/1: R = S / (1 − U) → se dispara cerca del 100 %", "En una cola eme eme uno, el tiempo de respuesta es el tiempo de servicio entre uno menos la utilización: al acercarse a uno, se dispara."),
    ("Amdahl: 10 % secuencial → máximo 10× de aceleración", "Y la ley de Amdahl: la mejora está limitada por la fracción que se acelera. Si el diez por ciento del programa es secuencial, la aceleración nunca superará diez veces, por muchos procesadores que se añadan.")])

sc(P2, "4.1 Rendimiento", "Observabilidad",
   "La observabilidad es la capacidad de comprender el estado interno de un sistema a partir de los datos que genera. Va más allá de la monitorización, que responde a preguntas conocidas, porque permite investigar problemas desconocidos en sistemas distribuidos.",
   [("Métricas: series temporales numéricas → alertas y tendencias", "Sus tres pilares. Métricas: valores numéricos a intervalos, series temporales, compactas y adecuadas para alertas, cuadros de mando y tendencias."),
    ("Registros (logs): eventos con marca de tiempo, mejor en JSON", "Registros o logs: mensajes con marca de tiempo que describen eventos, mejor estructurados en JSON, con el máximo detalle."),
    ("Trazas: recorrido de una petición por servicios · spans", "Trazas distribuidas: el recorrido completo de una petición por los servicios, formado por tramos o spans enlazados por un identificador de traza. Muestran dónde está la latencia o el error."),
    ("OpenTelemetry (CNCF, 2019): OpenTracing + OpenCensus · OTLP", "OpenTelemetry, proyecto de la CNCF de dos mil diecinueve, nacido de fusionar OpenTracing y OpenCensus: estándar abierto con API, SDK y colector para instrumentar métricas, registros y trazas de forma neutral, con el protocolo OTLP. Es el estándar de facto.")])

sc(P2, "4.2 Tipos", "Infraestructura y APM",
   "Tipos de monitorización.",
   [("Infraestructura: servidores, almacenamiento, red (SNMP, NetFlow), nube", "De infraestructura: servidores, almacenamiento con IOPS y latencia, red con SNMP, flujos NetFlow, sFlow o IPFIX y telemetría, hipervisores y contenedores, y nube con CloudWatch o Azure Monitor."),
    ("APM: agentes que instrumentan el código · trazas, SQL lento", "Monitorización del rendimiento de aplicaciones, APM: agentes que instrumentan el código o las máquinas virtuales de Java y punto net, con tiempos de transacciones, trazas, SQL lento, excepciones y mapas de dependencias."),
    ("Dynatrace · AppDynamics · New Relic · Datadog · Jaeger · Zipkin", "Herramientas APM: Dynatrace, AppDynamics, New Relic, Datadog, Elastic e Instana; libres: Jaeger, Zipkin, Grafana Tempo y SkyWalking."),
    ("Activa (sondea) vs pasiva (recibe) · con/sin agente · pull vs push", "Clasificaciones: activa, que sondea con ping, HTTP o SNMP, frente a pasiva, que observa el tráfico o recibe traps y syslog; con agente o sin agente; y modelo pull, como Prometheus, frente a push.")])

sc(P2, "4.2 Tipos", "Experiencia de usuario y SIEM",
   "La experiencia digital del usuario, DEM.",
   [("RUM: usuarios reales con JavaScript en la página", "Monitorización de usuarios reales, RUM: un JavaScript en la página o un SDK en la app recoge tiempos de carga, errores, ubicación y dispositivo de cada usuario real."),
    ("Core Web Vitals: LCP · INP (sustituye a FID en 2024) · CLS", "Incluye las Core Web Vitals de Google: LCP, carga del elemento principal; INP, capacidad de respuesta, que sustituyó al FID en dos mil veinticuatro; y CLS, estabilidad visual."),
    ("Sintética: robots que simulan transacciones 24 h", "Monitorización sintética o activa: robots que simulan periódicamente transacciones desde varias ubicaciones, las veinticuatro horas, aunque no haya usuarios, y detectan los problemas antes que ellos."),
    ("DEX del puesto · servicios de negocio", "También la experiencia del empleado en el puesto, DEX, y los indicadores de negocio, como trámites por hora."),
    ("SIEM: recoger, normalizar, correlacionar · ENS op.exp.8 y op.mon", "Y la seguridad con el SIEM: recoge, normaliza y correlaciona eventos de seguridad, como Splunk, QRadar, Sentinel o Wazuh. El ENS exige registro de actividad, op exp ocho, y monitorización del sistema, op mon.")])

sc(P2, "4.3 Alertas", "Umbrales y alertas",
   "Los umbrales y la gestión de alertas.",
   [("Umbrales: warning 80 % · crítico 95 % · histéresis y persistencia", "Los umbrales generan alertas con niveles de gravedad, por ejemplo advertencia al ochenta por ciento de disco y crítico al noventa y cinco, con histéresis y persistencia para evitar alertas por picos momentáneos."),
    ("Estáticos vs dinámicos (líneas base, anomalías)", "Pueden ser estáticos o dinámicos, con líneas base que aprenden el comportamiento normal según la hora y el día."),
    ("Notificación, guardias, escalado: PagerDuty, Opsgenie, Alertmanager", "Gestión de alertas: notificación por correo, SMS o apps, guardias on call y escalados con PagerDuty, Opsgenie o Alertmanager, y creación automática de incidencias."),
    ("Deduplicar, agrupar, suprimir en ventanas y dependientes (topología)", "Se deduplican, agrupan y correlacionan, y se suprimen en las ventanas de mantenimiento y las dependientes: si cae un conmutador, no se alerta por todos los equipos que hay detrás."),
    ("Fatiga de alertas → alertar por síntomas, no por causas", "Hay que evitar la fatiga de alertas: solo deben avisar con urgencia las alertas que exigen acción humana y afectan a usuarios. Mejor alertar por síntomas que por causas.")])

sc(P2, "4.3 Alertas", "SLI, SLO, SLA y presupuesto de errores",
   "Los objetivos de nivel de servicio de SRE.",
   [("SLI: la métrica (% de peticiones OK en < 300 ms)", "El ese ele i es la métrica: por ejemplo, el porcentaje de peticiones respondidas con éxito en menos de trescientos milisegundos."),
    ("SLO: el objetivo interno (99,9 % en 30 días)", "El ese ele o es el objetivo interno para ese indicador: el noventa y nueve coma nueve por ciento en treinta días."),
    ("SLA: acuerdo con el cliente, con consecuencias, menos exigente", "El ese ele a es el acuerdo con el cliente, con consecuencias si se incumple, y suele ser menos exigente que el ese ele o."),
    ("Error budget = 100 % − SLO: si se agota, prioriza fiabilidad", "Y el presupuesto de errores es cien menos el ese ele o: mientras quede, se despliegan cambios; si se agota, se prioriza la fiabilidad sobre las novedades."),
    ("Cuadros de mando (Grafana) · NOC · informes", "Todo se visualiza en cuadros de mando, con Grafana como herramienta libre más extendida, en el centro de operaciones de red, NOC, y en informes periódicos.")])

sc(P2, "4.4 Herramientas", "Herramientas de monitorización",
   "Las herramientas de monitorización.",
   [("Nagios (1999) · Icinga · Zabbix (muy usado en la AGE) · Centreon · Checkmk", "Clásicas de código abierto: Nagios, de mil novecientos noventa y nueve, con sus plugins, y sus derivados Icinga y Naemon; Zabbix, muy extendido en la Administración, con y sin agente, plantillas, descubrimiento y proxies; Centreon y Checkmk."),
    ("Red: LibreNMS, Observium, Cacti, MRTG · PRTG (comercial)", "Orientadas a red: LibreNMS, Observium, Cacti y MRTG; y PRTG de Paessler, comercial."),
    ("Prometheus (SoundCloud 2012, CNCF 2016): pull, exporters, PromQL", "Prometheus nació en SoundCloud en dos mil doce y entró en la CNCF en dos mil dieciséis: base de series temporales con modelo pull, que recoge métricas de los exporters, con el lenguaje PromQL, integración con Kubernetes y el Alertmanager. Se acompaña de Grafana."),
    ("Logs: ELK (Elasticsearch, Logstash, Kibana) · OpenSearch · Loki · Splunk", "Para registros: la pila ELK, con Elasticsearch, Logstash, Kibana y los Beats; su bifurcación OpenSearch; Graylog; Grafana Loki; Fluentd; y Splunk, comprado por Cisco en dos mil veinticuatro. Y el protocolo syslog, RFC cinco mil cuatrocientos veinticuatro."),
    ("Comerciales: Datadog, Dynatrace, New Relic, SCOM", "Plataformas comerciales integrales: Datadog, Dynatrace, New Relic, Splunk Observability, SolarWinds y Microsoft SCOM.")])

sc(P2, "4.4 Herramientas", "Diagnóstico y benchmarks",
   "Herramientas de diagnóstico y pruebas.",
   [("Linux: top, vmstat, iostat, sar (sysstat), strace, perf, eBPF", "En Linux: top y htop, vmstat para memoria y CPU, iostat para discos, sar del paquete sysstat con el histórico, ss, tcpdump, strace para llamadas al sistema, y perf y eBPF para trazar el núcleo con poca sobrecarga."),
    ("Load average 1-5-15 min > núcleos = saturación", "El load average es la carga media a uno, cinco y quince minutos; si se mantiene por encima del número de núcleos, hay saturación."),
    ("Windows: perfmon, Monitor de recursos, Sysinternals", "En Windows: el Administrador de tareas, el Monitor de recursos, el Monitor de rendimiento perfmon con contadores y recopiladores, y las herramientas Sysinternals."),
    ("Carga: JMeter, Gatling, k6, Locust", "Pruebas de carga, estrés, resistencia y picos con JMeter, Gatling, k6 o Locust."),
    ("Benchmarks: SPEC · TPC-C (OLTP) · TPC-H/DS (decisión) · LINPACK", "Y benchmarks: SPEC, con SPEC CPU o SPECvirt; TPC, con TPC C para transacciones OLTP y TPC H y TPC DS para sistemas de decisión; LINPACK para el Top quinientos; fio para discos e iperf para red. Los sintéticos son menos representativos que la carga real.")])

sc(P2, "5.1 Capacidad", "Gestión de la capacidad",
   "La gestión de la capacidad y el rendimiento garantiza que los servicios alcanzan el rendimiento acordado, satisfaciendo la demanda actual y futura de forma rentable.",
   [("Equilibrio: ni infra ni sobredimensionar", "Busca el equilibrio entre coste y capacidad: ni infradimensionar, que degrada y tira servicios, ni sobredimensionar, con recursos ociosos."),
    ("Capacidad del negocio: planes → requisitos", "Tiene tres niveles. Capacidad del negocio: traduce los planes, como la campaña de la renta o un proceso selectivo, en requisitos a medio y largo plazo."),
    ("Capacidad del servicio: rendimiento en producción (ANS)", "Capacidad del servicio: gestiona el rendimiento de los servicios en producción para cumplir los ANS."),
    ("Capacidad de los componentes: CPU, memoria, disco, red, licencias", "Y capacidad de los componentes: el uso de CPU, memoria, almacenamiento, red y licencias."),
    ("ENS op.pl.4 dimensionamiento · mp.s.4 denegación de servicio", "En el ENS, op punto pe ele cuatro exige un estudio de dimensionamiento previo de procesamiento, almacenamiento, comunicaciones, personal e instalaciones, revisado durante la vida del sistema; y eme pe punto ese cuatro protege frente a la denegación de servicio.")])

sc(P2, "5.1 Capacidad", "Actividades y plan de capacidad",
   "Las actividades de la gestión de la capacidad.",
   [("Monitorizar · analizar (tendencias, picos) · ajustar (tuning)", "Monitorizar el uso y el rendimiento; analizar tendencias, patrones y picos, cuellos de botella e infrautilización; y ajustar, el tuning, con consolidación y virtualización."),
    ("Gestión de la demanda: lotes de noche, cuotas, cita previa", "Gestión de la demanda: influir en el uso para adaptarlo a la capacidad, moviendo lotes a horas valle, con cuotas, escalonando plazos o con cita previa y colas virtuales."),
    ("Modelado y dimensionamiento", "Modelado y dimensionamiento, e implantación de los cambios de capacidad por la gestión de cambios."),
    ("CMIS: datos de negocio, servicio, componentes y costes", "Los datos se guardan en el sistema de información de la capacidad, ce eme i ese, con datos de negocio, servicios, componentes y costes."),
    ("Plan de capacidad (anual): uso, previsiones, opciones, costes", "Y el resultado es el plan de capacidad, normalmente anual: uso actual, previsiones de demanda, requisitos, opciones con costes y riesgos, y recomendaciones, alineado con el presupuesto y los plazos de contratación pública.")])

sc(P2, "5.2 Dimensionamiento", "Técnicas de predicción",
   "Las técnicas de dimensionamiento parten de caracterizar la carga: usuarios concurrentes, transacciones, volumen de datos y picos.",
   [("Tendencias: regresión sobre histórico (supone futuro = pasado)", "Análisis de tendencias: extrapolar el histórico por regresión o series temporales. Es la más sencilla, pero supone que el futuro será como el pasado."),
    ("Modelado analítico: colas, Kendall M/M/1, MVA · rápido, simplifica", "Modelado analítico con teoría de colas, en notación de Kendall, como eme eme uno, o redes de colas y el análisis del valor medio. Rápido y barato, pero simplifica."),
    ("Simulación (eventos discretos): más precisa, más cara", "Simulación, por ejemplo de eventos discretos: más precisa y flexible, pero más cara."),
    ("Benchmarks y pruebas de carga: lo más preciso y caro", "Benchmarks y pruebas de carga sobre prototipos o el sistema real: la técnica más precisa y la más costosa."),
    ("Calculadoras de fabricantes · regla empírica · what-if", "Y las calculadoras de los fabricantes, la regla empírica y el análisis de escenarios what if: ¿y si se duplican los usuarios?")])

sc(P2, "5.2 Dimensionamiento", "Escalado y estrategias",
   "Las estrategias para ajustar la capacidad.",
   [("Vertical (scale up): más recursos a un equipo · límite y SPOF", "Escalado vertical, scale up: más CPU o memoria al mismo equipo. Sencillo, pero limitado y con punto único de fallo."),
    ("Horizontal (scale out): más equipos + balanceador · sin estado", "Escalado horizontal, scale out: más equipos o instancias con un balanceador. Casi ilimitado y redundante, pero la aplicación debe estar diseñada sin estado o con estado compartido."),
    ("Nube: elasticidad, autoescalado (HPA), cloud bursting", "En la nube: elasticidad y autoescalado, como el Horizontal Pod Autoscaler de Kubernetes, y desbordamiento a la nube pública en picos, cloud bursting. También sobreasignación, thin provisioning, tiering, CDN y cachés."),
    ("Justo a tiempo · margen 20-30 % · lead · lag · match", "Estrategias de adquisición: justo a tiempo; con margen o headroom del veinte al treinta por ciento; por adelantado, lead; por detrás, lag, arriesgada; o escalonada, match."),
    ("FinOps: informar, optimizar, operar · rightsizing, reservas, spot", "Y FinOps, la gestión financiera de la nube, con sus fases informar, optimizar y operar: asignación de costes por etiquetas, rightsizing, apagar lo ocioso, instancias reservadas y spot.")])

sc(P2, "Repaso final", "Lo que no puede fallarte en el examen",
   "Cerramos con lo imprescindible.",
   [("Control-M · cron · Airflow (DAG) · RPA · SOAR · AIOps (Gartner)", "Operación: Control M, cron, Airflow con DAG, RPA, SOAR y AIOps."),
    ("USE (recurso) · RED (servicio) · 4 señales doradas", "Métodos: USE por recurso, RED por servicio y las cuatro señales doradas."),
    ("Little N = λR · Amdahl · utilización < 70-80 %", "Leyes: Little, ene igual a lambda por erre; Amdahl; y no pasar del setenta u ochenta por ciento de utilización."),
    ("Métricas, logs, trazas · OpenTelemetry · RUM vs sintética", "Observabilidad con métricas, registros y trazas, OpenTelemetry, y RUM frente a sintética."),
    ("SLI → SLO → SLA · capacidad: negocio, servicio, componentes", "Y el ese ele i, ese ele o, ese ele a con el presupuesto de errores, y los tres niveles de capacidad: negocio, servicio y componentes. Mucho ánimo.")])

PARTS = {1: P1, 2: P2}

import re as _re
_PH = {'ITIL': 'ítil', 'CMDB': 'ce eme de be', 'CMS': 'ce eme ese', 'DML': 'de eme ele', 'ITAM': 'itam', 'SAM': 'sam', 'ISO': 'iso', 'IEC': 'i e ce',
       'CIM': 'cim', 'DMTF': 'de eme te efe', 'CMDBf': 'ce eme de be efe', 'SNMP': 'ese ene eme pe', 'WMI': 'uve doble eme i', 'SSH': 'ese ese hache',
       'API': 'api', 'GLPI': 'ge ele pe i', 'OCS': 'o ce ese', 'IEEE': 'i triple e', 'ENS': 'e ene ese', 'YAML': 'yámel', 'AWX': 'a uve doble equis',
       'DSC': 'de ese ce', 'NAPALM': 'nápalm', 'NETCONF': 'netconf', 'RESTCONF': 'restconf', 'gNMI': 'ge ene eme i', 'SDN': 'ese de ene',
       'RFC': 'erre efe ce', 'CAB': 'cab', 'ECAB': 'e cab', 'DORA': 'dora', 'CI CD': 'ce i ce de', 'CI': 'ce i', 'CD': 'ce de', 'WSUS': 'uve doble sus',
       'SRE': 'ese erre e', 'AIOps': 'a i ops', 'ETL': 'e te ele', 'DAG': 'dag', 'RPA': 'erre pe a', 'SOAR': 'soar', 'ITOM': 'i tom',
       'ITSI': 'i te ese i', 'SIEM': 'siem', 'SLA': 'ese ele a', 'SLO': 'ese ele o', 'SLI': 'ese ele i', 'NOC': 'nok', 'USE': 'iús', 'RED': 'red',
       'TPS': 'te pe ese', 'IOPS': 'i ops', 'HTTP': 'hache te te pe', 'CPU': 'ce pe u', 'JSON': 'yeison', 'CNCF': 'ce ene ce efe', 'SDK': 'ese de ka',
       'OTLP': 'o te ele pe', 'APM': 'a pe eme', 'RUM': 'rum', 'DEM': 'de e eme', 'DEX': 'dex', 'LCP': 'ele ce pe', 'INP': 'i ene pe', 'FID': 'fid',
       'CLS': 'ce ele ese', 'IPFIX': 'i pe fix', 'ELK': 'e ele ka', 'SCOM': 'scom', 'SPEC': 'spec', 'TPC': 'te pe ce', 'OLTP': 'o ele te pe',
       'LINPACK': 'linpack', 'HPA': 'hache pe a', 'CMIS': 'ce eme i ese', 'MVA': 'eme uve a', 'FinOps': 'fin ops', 'ANS': 'a ene ese', 'SPOF': 'spof',
       'CDN': 'ce de ene', 'SMS': 'ese eme ese', 'VMware': 'uve eme wer', 'PromQL': 'prom cu ele', 'eBPF': 'e be pe efe', 'SoundCloud': 'saund claud'}
def _ph(t):
    for k, v in _PH.items(): t = _re.sub(r'(?<![\w/])' + _re.escape(k) + r'(?![\w/])', v, t)
    return t
for _P in PARTS.values():
    for _s in _P:
        _s['intro'] = _ph(_s['intro']); _s['items'] = [(a, _ph(b)) for a, b in _s['items']]
