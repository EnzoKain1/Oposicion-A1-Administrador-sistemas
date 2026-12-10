# Guion del tema IV.3: Mantenimiento, incidencias y copias de seguridad
TCODE = 'IV.3'; TL1 = 'Mantenimiento, incidencias'; TL2 = 'y copias de seguridad'
P1 = []; P2 = []
def sc(L, sec, title, intro, items): L.append(dict(sec=sec, title=title, intro=intro, items=items))

# ======================= PARTE 1 =======================
sc(P1, "Tema IV.3", "Mantenimiento, incidencias y copias",
   "Hola. Vamos con el tema tres del bloque cuatro: el mantenimiento de equipos e instalaciones, la gestión de incidencias y los procedimientos de copia de seguridad y recuperación. Lo he dividido en dos vídeos.",
   [("Parte 1: mantenimiento de equipos, del CPD y su contratación", "En esta primera parte veremos el mantenimiento: los conceptos de fiabilidad y disponibilidad, los tipos de mantenimiento, el mantenimiento de los equipos y de las instalaciones del centro de proceso de datos, y su contratación."),
    ("Parte 2: incidencias con ITIL, copias de seguridad y continuidad", "En la segunda, la gestión de incidencias según ITIL, el centro de servicio, los problemas y los incidentes de seguridad, y después las copias de seguridad y la recuperación ante desastres.")])

sc(P1, "1.1 Conceptos", "Qué es el mantenimiento",
   "Según la norma UNE EN trece mil trescientos seis, el mantenimiento es el conjunto de acciones técnicas, administrativas y de gestión, durante el ciclo de vida de un elemento, destinadas a conservarlo o devolverlo a un estado en el que pueda desarrollar la función requerida.",
   [("Equipos: servidores, PC, impresoras, móviles", "En las TIC abarca los equipos informáticos: servidores, ordenadores personales, portátiles, impresoras, periféricos y dispositivos móviles."),
    ("Comunicaciones, almacenamiento y software", "Los equipos de comunicaciones, como conmutadores, encaminadores, cortafuegos o puntos de acceso; el almacenamiento, con cabinas y bibliotecas de cintas; y el software."),
    ("Instalaciones del CPD: electricidad, clima, incendios, accesos", "Y las instalaciones de soporte: el centro de proceso de datos, con su alimentación eléctrica, SAI y grupos electrógenos, la climatización, la protección contra incendios, el control de accesos y el cableado."),
    ("Objetivos: disponibilidad, vida útil, menos averías, costes", "Sus objetivos: garantizar la disponibilidad y la fiabilidad cumpliendo los acuerdos de nivel de servicio, prolongar la vida útil, reducir averías y paradas, y equilibrar el coste del mantenimiento con el coste de los fallos."),
    ("Seguridad, normativa y garantías", "Y además mantener la seguridad, como exige el ENS, cumplir los reglamentos de seguridad industrial con sus revisiones obligatorias, y respetar las garantías de los fabricantes.")])

sc(P1, "1.1 Conceptos", "Fiabilidad, mantenibilidad y disponibilidad",
   "Tres conceptos y sus siglas son pregunta segura.",
   [("Fiabilidad: MTBF (reparables) · MTTF (no reparables)", "Fiabilidad: probabilidad de funcionar sin fallar durante un periodo. Se mide con el eme te be efe, tiempo medio entre fallos, en los elementos reparables, y el eme te te efe, tiempo medio hasta el fallo, en los no reparables. La tasa de fallos, lambda, es uno entre el eme te be efe."),
    ("Mantenibilidad: MTTR (tiempo medio de reparación)", "Mantenibilidad: facilidad y rapidez para reparar. Se mide con el eme te te erre, tiempo medio de reparación o restauración, desde que se detecta el fallo hasta que se restablece, con diagnóstico, repuestos, reparación y comprobación."),
    ("D = MTBF / (MTBF + MTTR)", "Disponibilidad: proporción del tiempo en que el elemento puede funcionar. Es el eme te be efe dividido entre la suma del eme te be efe y el eme te te erre."),
    ("Subir el MTBF y bajar el MTTR", "Para aumentarla hay que subir el eme te be efe, con equipos de calidad, mantenimiento preventivo y buen entorno, y bajar el eme te te erre, con repuestos, contratos con tiempos de intervención cortos, diagnóstico remoto, redundancia y personal formado.")])

sc(P1, "1.1 Conceptos", "Los nueves de la disponibilidad",
   "La disponibilidad se expresa en nueves, y conviene saberse la tabla de inactividad anual.",
   [("99 % → 87,6 horas al año", "Un noventa y nueve por ciento supone unas ochenta y siete coma seis horas de inactividad al año."),
    ("99,9 % → 8,76 horas", "El noventa y nueve coma nueve, tres nueves, unas ocho coma setenta y seis horas."),
    ("99,99 % → 52,6 minutos", "El noventa y nueve coma noventa y nueve, unos cincuenta y dos coma seis minutos."),
    ("99,999 % → 5,26 minutos", "Y el de cinco nueves, unos cinco coma veintiséis minutos al año. Cada nueve más divide la parada entre diez.")])

sc(P1, "1.1 Conceptos", "Sistemas en serie y en paralelo",
   "Cuando un sistema tiene varios componentes, la disponibilidad se combina de dos formas.",
   [("Serie: D = D1 × D2 → menor que cada componente", "En serie, el sistema falla si falla cualquier componente. La disponibilidad total es el producto, y por tanto menor que la de cada componente."),
    ("Paralelo: D = 1 − (1−D1)(1−D2) → mayor", "En paralelo, con redundancia, el sistema solo falla si fallan todos. La disponibilidad es uno menos el producto de las indisponibilidades, y es mayor."),
    ("Dos servidores al 99 % en paralelo → 99,99 %", "Ejemplo típico: dos servidores en paralelo con un noventa y nueve por ciento cada uno dan un noventa y nueve coma noventa y nueve."),
    ("SPOF: punto único de fallo → redundancia", "El punto único de fallo, o ese pe o efe, es el componente cuyo fallo para todo el sistema. Se elimina con redundancia: fuentes y ventiladores redundantes, discos en RAID, enlaces agregados, clústeres y doble línea eléctrica con dos SAI.")])

sc(P1, "1.1 Conceptos", "La curva de la bañera",
   "La curva de la bañera describe la tasa de fallos del hardware a lo largo de su vida.",
   [("Mortalidad infantil: fallos altos y decrecientes", "Primero, la mortalidad infantil: tasa de fallos alta y decreciente, por defectos de fabricación o instalación. Se detectan con las pruebas de quemado, burn-in, y los cubre la garantía."),
    ("Vida útil: baja y constante, fallos aleatorios", "Después, la vida útil: tasa de fallos baja y casi constante, con fallos aleatorios."),
    ("Desgaste: creciente → renovar", "Y al final el desgaste o envejecimiento: la tasa de fallos crece. Es el momento de sustituir o renovar el equipo."),
    ("El software no se desgasta, se deteriora con los cambios", "Ojo: el software no se desgasta, pero se deteriora con los cambios.")])

sc(P1, "1.2 Tipos", "Correctivo y preventivo",
   "Pasamos a los tipos de mantenimiento, según la UNE EN trece mil trescientos seis.",
   [("Correctivo: después del fallo · reactivo", "Correctivo: se hace después de un fallo, para restablecer el elemento. Es reactivo."),
    ("Inmediato o diferido · run-to-failure", "Puede ser inmediato, urgente, o diferido, programado para después cuando el fallo no es crítico o hay redundancia. No requiere planificación y aprovecha la vida de los componentes, pero provoca paradas imprevistas y reparaciones caras. Es aceptable en elementos no críticos, baratos o redundantes: la estrategia de funcionar hasta el fallo, run to failure."),
    ("Preventivo: intervalos predeterminados, antes del fallo", "Preventivo: se hace a intervalos predeterminados o según criterios, como horas de uso, ciclos o calendario, antes del fallo, para reducir su probabilidad. Es proactivo y planificado."),
    ("Limpieza, filtros, baterías SAI (3-5 años), firmware, parches", "Ejemplos: limpieza del polvo de ventiladores y disipadores, cambio de filtros de climatización y de baterías de los SAI, que duran de tres a cinco años, pruebas de grupos electrógenos, actualización de firmware y controladores, parches y comprobación de copias."),
    ("Ventaja: ventanas de mantenimiento · riesgo: sobremantenimiento", "Ventaja: reduce averías y permite planificar en ventanas de mantenimiento. Inconvenientes: puede cambiar piezas aún en buen estado, el sobremantenimiento, y las propias intervenciones pueden introducir fallos.")])

sc(P1, "1.2 Tipos", "Mantenimiento predictivo",
   "El mantenimiento predictivo, o basado en la condición, es en la norma un tipo de preventivo.",
   [("Supervisa el estado real e interviene justo antes del fallo", "Supervisa de forma continua o periódica el estado real de los equipos con sensores y monitorización, detecta los síntomas de degradación y predice el fallo, interviniendo justo antes."),
    ("S.M.A.R.T. de discos · desgaste de SSD (TBW)", "En las TIC: los atributos S.M.A.R.T. de los discos duros, como sectores reasignados, errores de lectura o temperatura, y el desgaste de los SSD, con el porcentaje de vida restante y los terabytes escritos."),
    ("Temperatura, humedad, baterías, errores ECC, termografía", "También la temperatura y humedad del CPD, ventiladores y fuentes, la impedancia de las baterías del SAI, los errores de memoria ECC corregibles, la termografía de los cuadros eléctricos para ver puntos calientes, y las vibraciones."),
    ("AIOps · call home del fabricante", "Y cada vez más, aprendizaje automático sobre la telemetría, AIOps, y la monitorización remota de los fabricantes, que abre la incidencia y envía el repuesto antes del fallo: el call home."),
    ("Proactivo o de mejora: eliminar la causa raíz", "Se distingue del mantenimiento proactivo o de mejora, que busca eliminar las causas raíz de los fallos recurrentes con rediseño o mejores condiciones.")])

sc(P1, "1.2 Tipos", "Otros tipos y niveles",
   "Hay más clasificaciones que conviene conocer.",
   [("Adaptativo y perfectivo (evolutivo): ampliaciones, mejoras", "Adaptativo y perfectivo, o evolutivo: sobre todo en software; en hardware, ampliaciones de memoria o disco y mejoras."),
    ("Técnico-legal: revisiones obligatorias · empresas habilitadas y OCA", "Técnico legal o reglamentario: revisiones obligatorias por normativa, hechas por empresas mantenedoras habilitadas y organismos de control autorizados, o ce a."),
    ("RIPCI (RD 513/2017) · REBT (RD 842/2002) · RITE (RD 1027/2007)", "Los reglamentos clave: el de instalaciones de protección contra incendios, RIPCI, real decreto quinientos trece de dos mil diecisiete, con revisiones trimestrales, semestrales, anuales y quinquenales; el electrotécnico de baja tensión, REBT, real decreto ochocientos cuarenta y dos de dos mil dos; y el de instalaciones térmicas, RITE, real decreto mil veintisiete de dos mil siete."),
    ("De uso o primer nivel: el propio usuario", "De uso o de primer nivel: lo hace el propio usuario u operador: limpieza básica, cambio de tóner y papel, comprobaciones visuales."),
    ("Niveles 1 a 5: usuario → técnico → especialista → fabricante → fábrica", "Y los cinco niveles de mantenimiento por complejidad: primero, usuario u operador; segundo, técnicos con herramientas básicas; tercero, técnicos especializados; cuarto, el fabricante o un taller especializado; y quinto, reconstrucción o renovación en fábrica.")])

sc(P1, "1.2 Tipos", "TPM, RCM y estrategia",
   "Dos filosofías de gestión del mantenimiento.",
   [("TPM: Nakajima, años 70 · cero averías, defectos, accidentes · OEE", "El mantenimiento productivo total, te pe eme, nació en Japón con Seiichi Nakajima en los años setenta. Implica a todo el personal, también a los operadores con el mantenimiento autónomo, y persigue cero averías, cero defectos y cero accidentes. Su indicador es la eficacia global de los equipos, o e e."),
    ("RCM: estrategia por modos de fallo y consecuencias · AMFE", "El mantenimiento centrado en la fiabilidad, erre ce eme, determina la estrategia óptima de cada elemento según sus modos de fallo y sus consecuencias, con el análisis AMFE."),
    ("Predictivo solo si hay intervalo P-F mayor que la inspección", "En RCM, una tarea predictiva solo es aplicable si existe un intervalo pe efe identificable, el tiempo entre detectar el fallo potencial y el fallo funcional, y si es mayor que el intervalo de inspección."),
    ("Estrategia: combinar según criticidad, coste, redundancia y ANS", "La estrategia real combina tipos según la criticidad, el coste, la redundancia y los ANS: preventivo y predictivo para servidores e instalaciones críticas, y correctivo para periféricos no críticos.")])

sc(P1, "1.3 Equipos", "Puestos de usuario",
   "Veamos el mantenimiento por tipo de equipo, empezando por los puestos de usuario.",
   [("Correctivo con equipo de reserva (swap)", "Correctivo: diagnóstico y reparación o sustitución de componentes; y para minimizar el tiempo sin servicio, sustitución del equipo completo por uno de reserva, el swap, reparando después."),
    ("Preventivo: SO, antivirus/EDR, firmware, discos y baterías", "Preventivo: limpieza, actualización del sistema, del antivirus o EDR y del firmware, y comprobación de discos y baterías de portátiles."),
    ("Gestión centralizada: Intune, Configuration Manager, GLPI", "Gestión centralizada con herramientas como Microsoft Intune, Configuration Manager, Ivanti, ManageEngine o GLPI: inventario, distribución de software, actualizaciones, control remoto y despliegue de imágenes o maquetas."),
    ("Renovación del parque: 4 a 6 años", "Renovación periódica del parque, con un ciclo de vida típico de cuatro a seis años."),
    ("VDI: Citrix, Horizon, Azure Virtual Desktop, Windows 365", "Y la virtualización del puesto, uve de i: el escritorio corre en el CPD y se accede desde un cliente ligero, lo que simplifica el mantenimiento. Ejemplos: Citrix, VMware Horizon, Azure Virtual Desktop y Windows trescientos sesenta y cinco.")])

sc(P1, "1.3 Equipos", "Servidores y gestión fuera de banda",
   "En los servidores manda el mantenimiento preventivo y predictivo.",
   [("BMC: IPMI o Redfish · funciona con el SO caído", "Se supervisa el hardware con la controladora de gestión fuera de banda, la be eme ce, mediante el protocolo IPMI o el más moderno Redfish. Funciona incluso con el sistema operativo caído."),
    ("iLO (HPE) · iDRAC (Dell) · XClarity (Lenovo) · CIMC (Cisco)", "Cada fabricante tiene la suya: iLO de HPE, iDRAC de Dell, XClarity de Lenovo y CIMC de Cisco."),
    ("Consola remota, encendido, medios virtuales, sensores", "Permiten consola remota, encender y apagar, montar medios virtuales y vigilar temperaturas, ventiladores, fuentes, discos y memoria, con alertas e incidencias automáticas al fabricante."),
    ("Firmware según matriz de compatibilidad", "Se actualizan de forma coordinada el firmware de BIOS, controladoras RAID, tarjetas de red y BMC, siguiendo las matrices de compatibilidad del fabricante."),
    ("Hot swap: discos, fuentes, ventiladores sin parar", "Y los componentes redundantes, discos, fuentes y ventiladores, se cambian en caliente, hot swap, sin parar el servidor. Además se gestionan repuestos críticos y contratos de soporte.")])

sc(P1, "1.3 Equipos", "Red, impresión e inventario",
   "Más equipos.",
   [("Red: parches, copia de configuración (Oxidized, RANCID), fin de vida", "Comunicaciones: actualizar el sistema de los equipos de red y sus parches, hacer copia de la configuración con herramientas como Oxidized o RANCID, supervisar por SNMP, redundar, y sustituirlos al llegar el fin de vida o de soporte del fabricante."),
    ("MPS: pago por página · impresión segura con tarjeta o PIN", "Impresoras: a menudo con servicios gestionados de impresión, eme pe ese, pagando por página con consumibles y mantenimiento incluidos, e impresión segura que se libera con tarjeta o PIN."),
    ("ITAM / CMDB: registro de todos los activos", "Inventario y gestión de activos, ITAM: registrar todos los equipos con ubicación, usuario, configuración, garantía, contratos e historial, en una base de activos o en la CMDB."),
    ("Etiquetado (código de barras, RFID) · descubrimiento automático", "Con etiquetado por código de barras o RFID y descubrimiento automático en la red."),
    ("ENS op.exp.1: inventario de activos", "Es la base del mantenimiento y de la seguridad: el ENS exige el inventario de activos en la medida op punto exp punto uno.")])

sc(P1, "1.3 Equipos", "Retirada de equipos",
   "Y al final de la vida útil, la retirada.",
   [("CCN-STIC 305: borrado seguro y destrucción", "Los soportes se borran de forma segura o se destruyen, según la guía CCN STIC trescientos cinco."),
    ("Sobrescritura · borrado criptográfico · Secure Erase · desmagnetización · trituración", "Métodos: sobrescritura en discos magnéticos; borrado criptográfico, destruyendo la clave de un disco cifrado; Secure Erase o Sanitize del firmware en los SSD; desmagnetización; y destrucción física por trituración, con certificado."),
    ("ENS mp.si.5", "Es la medida eme pe punto ese i punto cinco del ENS."),
    ("RAEE (RD 110/2015) · reutilización y donación", "Y la gestión de los residuos de aparatos eléctricos y electrónicos, RAEE, regulada por el real decreto ciento diez de dos mil quince, además de la reutilización o donación en una lógica de economía circular.")])

sc(P1, "1.4 Instalaciones del CPD", "Alimentación eléctrica",
   "Pasamos a las instalaciones del CPD, empezando por la energía.",
   [("Dos acometidas de distintas subestaciones", "Acometidas, preferiblemente dos, de distintas subestaciones, y cuadros eléctricos revisados con termografía."),
    ("SAI: offline · line-interactive · online de doble conversión", "Los SAI o UPS dan energía en los cortes y estabilizan la tensión. Tipos: offline o standby, line interactive, y online de doble conversión, el recomendado en los CPD porque aísla totalmente la carga de la red."),
    ("Baterías, pruebas de autonomía, bypass · N+1 o 2N", "Se mantienen las baterías, se prueba la autonomía y se usa el bypass de mantenimiento. Configuraciones redundantes ene más uno o dos ene."),
    ("Grupo electrógeno: el SAI cubre hasta que arranca", "El grupo electrógeno diésel asume la carga en cortes prolongados tras arrancar; el SAI cubre ese intervalo. Se prueba en vacío y con carga y se revisan combustible, aceite, filtros y refrigerante."),
    ("PDU inteligentes · puesta a tierra · sobretensiones", "Y en los bastidores, las PDU, unidades de distribución de energía, inteligentes y monitorizables, además de la puesta a tierra y la protección contra sobretensiones.")])

sc(P1, "1.4 Instalaciones del CPD", "Climatización",
   "La climatización.",
   [("CRAC y CRAH · free cooling", "Climatización de precisión con equipos CRAC y CRAH, enfriadoras y enfriamiento gratuito, free cooling, aprovechando el aire exterior frío."),
    ("ASHRAE: 18 a 27 °C en la entrada de aire", "El rango recomendado por ASHRAE para los equipos de TI es de dieciocho a veintisiete grados en la entrada de aire."),
    ("Humedad: ni condensación ni electricidad estática", "Se controla también la humedad, para evitar condensación y electricidad estática."),
    ("Pasillos fríos y calientes con confinamiento", "Los bastidores se organizan en pasillos fríos y calientes, con confinamiento para no mezclar el aire."),
    ("Filtros y detección de fugas de agua", "Y se limpian y cambian filtros y se detectan fugas de agua.")])

sc(P1, "1.4 Instalaciones del CPD", "Protección contra incendios",
   "Protección contra incendios, otro clásico.",
   [("Detección: humo, por aspiración (precoz)", "Detección: detectores de humo convencionales e inteligentes, y sistemas por aspiración, muy sensibles, para detección precoz."),
    ("Gases inertes: IG-541 (Inergen), IG-55 (Argonita), N2", "Extinción con gases limpios que no dañan equipos ni dejan residuos. Gases inertes, que reducen el oxígeno: IG quinientos cuarenta y uno o Inergen, IG cincuenta y cinco o Argonita, y nitrógeno."),
    ("Químicos: FM-200 (eliminándose) · Novec 1230 (3M dejó de fabricarlo en 2025)", "Agentes químicos: el FM doscientos, en eliminación por su efecto invernadero, y el Novec mil doscientos treinta, que 3M dejó de fabricar en dos mil veinticinco. También agua nebulizada."),
    ("Agua convencional desaconsejada · extintores de CO2", "El agua convencional está desaconsejada en las salas de equipos. Extintores manuales de CO dos, y mantenimiento según el RIPCI por empresas habilitadas.")])

sc(P1, "1.4 Instalaciones del CPD", "Seguridad física, DCIM y PUE",
   "Completamos las instalaciones.",
   [("Accesos: tarjeta, biometría, esclusas · CCTV · inundación", "Seguridad física: control de accesos con tarjeta, biometría y esclusas, videovigilancia, detección de intrusión y detectores de agua bajo el suelo técnico."),
    ("Cableado etiquetado · bastidores en U · suelo técnico", "Cableado ordenado y etiquetado, gestión del espacio de los bastidores en unidades U, suelo técnico y falso techo."),
    ("DCIM (CPD) · BMS (edificio)", "Monitorización con DCIM, gestión de la infraestructura del CPD: energía, temperatura, espacio y capacidad; y BMS, la gestión técnica del edificio."),
    ("PUE = energía total / energía TI · ideal 1", "La eficiencia se mide con el PUE: energía total de la instalación entre la energía de los equipos de TI. El ideal es uno."),
    ("ENS mp.if: áreas, acondicionamiento, energía, incendios, inundaciones", "Y el ENS, en las medidas eme pe punto i efe, exige áreas separadas con control de acceso, acondicionamiento de locales, energía eléctrica con respaldo en categoría media o alta, protección frente a incendios e inundaciones, y registro de entrada y salida de equipos.")])

sc(P1, "1.5 Contratación", "Modalidades y contratos de soporte",
   "Por último, la contratación y gestión del mantenimiento.",
   [("Propios · externalizado (fabricante o terceros) · mixto", "Modalidades: medios propios; externalizado con el fabricante o con terceros, que a veces dan soporte a equipos ya fuera del soporte oficial; o mixto, lo más habitual en la Administración."),
    ("Cobertura 8×5 o 24×7", "Los contratos fijan el alcance y el horario de cobertura: ocho por cinco, ocho horas cinco días laborables, o veinticuatro por siete."),
    ("Tiempos: respuesta · intervención · resolución (NBD, 4 h)", "Y los ANS: tiempo de respuesta, de intervención in situ y de resolución, por ejemplo el siguiente día laborable, NBD, o cuatro horas para equipos críticos."),
    ("Retención de discos (keep your drive)", "También los repuestos, con la retención de los discos averiados, keep your drive, para no entregar soportes con información al fabricante."),
    ("Seguridad: ENS del proveedor · encargado del tratamiento", "Y condiciones de seguridad y confidencialidad: el proveedor debe estar certificado o declarar la conformidad con el ENS, y firmar un acuerdo de encargado del tratamiento si accede a datos personales.")])

sc(P1, "1.5 Contratación", "Contratación pública y gestión",
   "En el sector público y en el día a día.",
   [("Ley 9/2017: servicios hasta 5 años con prórrogas (art. 29)", "Con la Ley nueve de dos mil diecisiete, los contratos de servicios de mantenimiento duran como máximo cinco años incluidas las prórrogas, artículo veintinueve."),
    ("Acuerdos marco de la DGRCC · garantía en suministros", "A menudo se usan los acuerdos marco de la dirección general de racionalización y centralización de la contratación, y los contratos de suministro incluyen un periodo de garantía con mantenimiento in situ."),
    ("Planificación, órdenes de trabajo, ventanas, gestión de cambios", "Gestión: calendario de preventivo, órdenes de trabajo, ventanas de mantenimiento comunicadas con antelación y coordinación con la gestión de cambios."),
    ("GMAO · indicadores MTBF, MTTR, ANS · obsolescencia", "Historial en la herramienta o en un GMAO, gestión del mantenimiento asistida por ordenador; indicadores como eme te be efe, eme te te erre, disponibilidad y cumplimiento de ANS; y gestión de la obsolescencia, renovando antes del fin del soporte.")])

sc(P1, "Fin de la parte 1", "Repaso de la primera parte",
   "Repasamos lo esencial de la primera parte.",
   [("D = MTBF / (MTBF + MTTR) · 99,9 % ≈ 8,76 h/año", "Disponibilidad: eme te be efe entre eme te be efe más eme te te erre. Tres nueves son unas ocho horas y tres cuartos al año."),
    ("Serie: menor · paralelo: mayor · curva de la bañera", "En serie la disponibilidad baja; en paralelo sube. Y la curva de la bañera: mortalidad infantil, vida útil y desgaste."),
    ("Correctivo · preventivo · predictivo (S.M.A.R.T.) · TPM · RCM", "Tipos: correctivo tras el fallo, preventivo a intervalos, y predictivo según la condición, como S.M.A.R.T. Y las filosofías TPM y RCM."),
    ("SAI online doble conversión · 18-27 °C · gases limpios · PUE", "En el CPD: SAI online de doble conversión, dieciocho a veintisiete grados según ASHRAE, extinción con gases limpios y el PUE."),
    ("CCN-STIC 305 · mp.si.5 · op.exp.1 · RIPCI", "Y la retirada segura según la CCN STIC trescientos cinco. Nos vemos en la segunda parte.")])

# ======================= PARTE 2 =======================
sc(P2, "Tema IV.3 · Parte 2", "Incidencias y copias de seguridad",
   "Bienvenido a la segunda parte del tema tres del bloque cuatro.",
   [("2. Gestión de incidencias (ITIL)", "Empezamos con la gestión de incidencias según ITIL: conceptos, proceso, centro de servicio, problemas e incidentes de seguridad."),
    ("3. Copias de seguridad y recuperación", "Y seguimos con las copias de seguridad: tipos, soportes, buenas prácticas y la recuperación ante desastres.")])

sc(P2, "2.1 ITIL", "El marco ITIL",
   "ITIL es el marco de buenas prácticas para la gestión de servicios de TI, ITSM. Lo creó la CCTA del Gobierno británico a finales de los ochenta, y hoy lo gestiona PeopleCert, que compró AXELOS en dos mil veintiuno.",
   [("v2 (2000): soporte y provisión del servicio", "ITIL versión dos, de dos mil, se dividía en soporte del servicio, con incidencias, problemas, configuración, cambios y versiones, y provisión del servicio, con niveles de servicio, capacidad, disponibilidad, continuidad y gestión financiera."),
    ("v3 (2007/2011): ciclo de vida en 5 fases, 26 procesos", "ITIL versión tres, de dos mil siete y revisada en dos mil once: el ciclo de vida del servicio en cinco fases: estrategia, diseño, transición, operación y mejora continua, con veintiséis procesos. Las incidencias están en Operación del Servicio."),
    ("ITIL 4 (2019): SVS, 4 dimensiones, 34 prácticas", "ITIL cuatro, de dos mil diecinueve: cocreación de valor, con el sistema de valor del servicio, ese uve ese, el modelo de cuatro dimensiones y treinta y cuatro prácticas, integrando Agile, Lean y DevOps."),
    ("Cadena de valor: planificar, mejorar, involucrar, diseñar y transición, obtener/construir, entregar y soporte", "La cadena de valor tiene seis actividades: planificar, mejorar, involucrar, diseñar y hacer la transición, obtener o construir, y entregar y dar soporte.")])

sc(P2, "2.1 ITIL", "Principios de ITIL 4 e ISO 20000",
   "Los siete principios rectores de ITIL cuatro.",
   [("Valor · comenzar donde se está · iterar con retroalimentación", "Centrarse en el valor; comenzar donde se está; y progresar iterativamente con retroalimentación."),
    ("Colaborar y visibilidad · holístico · simple · optimizar y automatizar", "Colaborar y promover la visibilidad; pensar y trabajar de forma holística; mantenerlo simple y práctico; y optimizar y automatizar."),
    ("ISO/IEC 20000-1:2018: SGS certificable (de BS 15000)", "La norma ISO IEC veinte mil, de dos mil cinco, procede de la británica BS quince mil. Su parte uno, de dos mil dieciocho, fija los requisitos de un sistema de gestión del servicio y es certificable."),
    ("COBIT · MOF · FitSM · VeriSM · SIAM", "Otros marcos: COBIT de ISACA para el gobierno de TI, MOF de Microsoft, FitSM, VeriSM, y SIAM para gestionar servicios con múltiples proveedores.")])

sc(P2, "2.2 Conceptos", "Incidencia, problema y error conocido",
   "Las definiciones de ITIL son pregunta casi segura.",
   [("Incidencia: interrupción no planificada o reducción de calidad", "Incidencia: interrupción no planificada de un servicio o reducción de su calidad. ITIL tres añadía el fallo de un elemento de configuración que aún no afecta al servicio, como un disco de un RAID."),
    ("Problema: causa (desconocida) de una o más incidencias", "Problema: la causa, o causa potencial, de una o más incidencias, desconocida al abrir el registro."),
    ("Incidencias: restablecer rápido · problemas: eliminar la causa raíz", "La gestión de incidencias busca restablecer el servicio lo antes posible; la de problemas, encontrar y eliminar la causa raíz para que no se repita."),
    ("Error conocido: causa identificada, aún sin resolver", "Error conocido: problema ya analizado, con la causa raíz identificada y quizá una solución provisional, pero sin resolver."),
    ("Workaround (solución provisional) · KEDB", "La solución provisional, workaround, reduce o elimina el impacto sin resolver del todo, como reiniciar un servicio o usar otra impresora. La base de datos de errores conocidos, KEDB, y la base de conocimiento aceleran las incidencias recurrentes.")])

sc(P2, "2.2 Conceptos", "Petición, evento e incidencia mayor",
   "Más conceptos que no hay que confundir.",
   [("Petición de servicio: algo normal, no hay fallo", "Petición de servicio: solicitud de algo que forma parte de la prestación normal y no es un fallo: un alta, restablecer una contraseña, instalar software autorizado o pedir un equipo. Se gestiona con catálogo de servicios y portal de autoservicio."),
    ("Evento: cambio de estado relevante · informativo, advertencia, excepción", "Evento: cualquier cambio de estado relevante para la gestión, como una alarma de CPU al noventa por ciento. La gestión de eventos los detecta, filtra, correlaciona y clasifica en informativos, de advertencia o de excepción; algunos generan incidencias."),
    ("Incidencia mayor: procedimiento y responsable propios, revisión posterior", "Incidencia grave o mayor: impacto muy alto en el negocio. Tiene procedimiento específico, plazos más cortos, un gestor dedicado, comunicación frecuente y revisión posterior obligatoria."),
    ("Incidente de seguridad: procedimiento específico", "E incidente de seguridad: suceso inesperado o no deseado que perjudica la seguridad del sistema. Va por un procedimiento propio.")])

sc(P2, "2.3 Proceso", "Fases de la gestión de incidencias",
   "El objetivo es minimizar el impacto restableciendo el servicio lo antes posible dentro de los ANS, aunque sea con una solución provisional. Estas son sus fases.",
   [("1. Detección y registro (todas, con ID único)", "Uno: detección y registro. Por aviso del usuario, por la monitorización, idealmente antes que el usuario, o por un técnico. Todas se registran, con identificador único, fecha, usuario, síntomas, servicio y canal."),
    ("2. Categorización · 3. Priorización", "Dos: categorización, por ejemplo hardware, red o una aplicación. Tres: priorización."),
    ("4. Diagnóstico inicial en el primer nivel (FCR)", "Cuatro: diagnóstico inicial en el primer nivel, con guiones, base de conocimiento y control remoto. La resolución en el primer contacto, efe ce erre, es un indicador clave."),
    ("5. Escalado · 6. Investigación y diagnóstico", "Cinco: escalado si no se resuelve. Seis: investigación y diagnóstico detallados: qué falló, cuándo, qué cambios recientes hubo, registros, reproducción."),
    ("7. Resolución y recuperación · 8. Cierre", "Siete: resolución y recuperación, con pruebas; si hace falta modificar la infraestructura, se tramita como cambio, de emergencia si urge. Y ocho: cierre, confirmado con el usuario, documentado, abriendo un problema si procede y con encuesta de satisfacción."),
    ("El service desk mantiene la propiedad hasta el cierre", "Durante todo el proceso, el centro de servicio mantiene la propiedad de la incidencia y comunica con el usuario, aunque se escale.")])

sc(P2, "2.3 Proceso", "Impacto, urgencia y prioridad",
   "La prioridad se obtiene de una matriz.",
   [("Impacto: alcance sobre el negocio", "El impacto es el alcance o efecto sobre el negocio: usuarios o servicios afectados, criticidad, ciudadanos, dinero, imagen o consecuencias legales."),
    ("Urgencia: rapidez necesaria", "La urgencia es la rapidez con la que debe resolverse: cuánto se puede esperar antes de que el impacto sea significativo."),
    ("Prioridad = impacto × urgencia: de 1 (crítica) a 5", "Combinando tres niveles de impacto y tres de urgencia salen prioridades de uno, crítica, a cinco, planificable."),
    ("Cada prioridad con su tiempo de respuesta y resolución", "Cada prioridad tiene sus tiempos objetivo según los ANS; por ejemplo, la crítica: respuesta en quince minutos y resolución en cuatro horas.")])

sc(P2, "2.3 Proceso", "Escalado funcional y jerárquico",
   "Hay dos tipos de escalado, y la pregunta suele estar en distinguirlos.",
   [("Funcional (horizontal): a más conocimiento técnico", "Escalado funcional u horizontal: se pasa a un grupo con más conocimiento técnico o especializado: segundo nivel, como sistemas, redes o aplicaciones, o tercer nivel, especialistas, desarrolladores, proveedores y fabricantes."),
    ("Jerárquico (vertical): a la dirección", "Escalado jerárquico o vertical: se informa o implica a los niveles de responsabilidad superiores cuando la incidencia es grave, se va a incumplir el ANS o hacen falta decisiones o recursos."),
    ("Modelos de incidencia para las recurrentes", "Para las incidencias recurrentes se usan modelos de incidencia: procedimientos predefinidos con pasos, responsables, plazos y escalados.")])

sc(P2, "2.4 Service desk", "El centro de servicio",
   "El centro de servicio, service desk, CAU o mesa de ayuda, es el punto único de contacto, ese pe o ce, entre el proveedor de TI y los usuarios. En ITIL cuatro es una práctica; en ITIL tres era una función.",
   [("Local", "Tipos: local, en la misma ubicación que los usuarios."),
    ("Centralizado", "Centralizado: un único centro para todas las sedes, más eficiente."),
    ("Virtual: distribuido, pero se percibe como uno", "Virtual: el personal está repartido, incluso en teletrabajo, pero los usuarios lo perciben como un único centro."),
    ("Follow the sun: zonas horarias → 24 horas", "Y sigue al sol, follow the sun: centros en distintas zonas horarias que se pasan el servicio para cubrir las veinticuatro horas.")])

sc(P2, "2.4 Service desk", "Niveles de soporte",
   "Los niveles de soporte definen el escalado funcional.",
   [("N0: autoservicio, portal, chatbots", "Nivel cero: autoservicio, con el portal, la base de conocimiento, el restablecimiento de contraseñas y asistentes virtuales, cada vez más con IA generativa."),
    ("N1: el service desk · incidencias sencillas", "Nivel uno: el centro de servicio. Registra, clasifica, prioriza, hace el diagnóstico inicial y resuelve lo sencillo y conocido."),
    ("N2: técnicos especializados · soporte in situ", "Nivel dos: técnicos especializados en sistemas, redes, bases de datos o aplicaciones, y soporte in situ."),
    ("N3: expertos, desarrolladores, fabricantes", "Nivel tres: expertos, arquitectos, desarrolladores, proveedores y fabricantes."),
    ("Shift-left: bajar la resolución a niveles inferiores", "El enfoque shift left busca desplazar la resolución hacia los niveles inferiores, con conocimiento documentado y automatización, para ganar tiempo y ahorrar costes.")])

sc(P2, "2.4 Service desk", "Herramientas y canales",
   "Las herramientas y los canales del centro de servicio.",
   [("Canales: teléfono (ACD, IVR), correo, portal, chat → omnicanal", "Canales: teléfono, con distribución automática de llamadas, ACD, y respuesta de voz interactiva, IVR; correo; portal web; chat; asistentes virtuales; y atención presencial, integrados en una plataforma omnicanal."),
    ("ServiceNow · BMC Helix · Jira Service Management · Ivanti", "Herramientas ITSM: ServiceNow, BMC Helix, antes Remedy, Jira Service Management, Ivanti Neurons, ManageEngine ServiceDesk Plus y Freshservice."),
    ("Libres: GLPI (muy usado en la AGE), OTRS/Znuny, iTop, osTicket", "De código abierto: GLPI, muy usado en la Administración española, OTRS o Znuny, iTop, osTicket y Request Tracker."),
    ("Tiques, flujos, catálogo, CMDB, ANS, integración con monitorización", "Funciones: tiques de incidencias, peticiones, problemas y cambios, flujos de trabajo, catálogo y portal, base de conocimiento, CMDB, alertas de ANS e integración con la monitorización, el correo y el directorio."),
    ("Control remoto: TeamViewer, AnyDesk, Quick Assist", "Y control remoto de los puestos con TeamViewer, AnyDesk o Asistencia Rápida de Windows.")])

sc(P2, "2.4 Service desk", "Indicadores y ANS",
   "Indicadores y acuerdos de servicio.",
   [("KPI: MTTR, % en plazo, FCR, escaladas, reabiertas, backlog, CSAT", "Indicadores: número de incidencias, tiempos medios de respuesta y resolución, porcentaje resuelto en plazo, resolución en el primer contacto, escaladas, reabiertas, pendientes o backlog, tasa de abandono de llamadas y satisfacción, CSAT. Y los XLA, acuerdos de nivel de experiencia."),
    ("ANS/SLA: con el cliente", "El ANS o SLA es el acuerdo documentado entre el proveedor y el cliente: servicios, niveles de calidad como disponibilidad, tiempos de respuesta y resolución, horarios, indicadores, responsabilidades y penalizaciones."),
    ("OLA: interno entre grupos de soporte", "El OLA, acuerdo de nivel operativo, es interno, entre grupos de soporte de la propia organización, para sostener los ANS."),
    ("UC: contrato con proveedores externos", "Y el UC, contrato de soporte, underpinning contract, es el contrato con los proveedores externos, coherente con los ANS. Todo lo gestiona la práctica de gestión de niveles de servicio.")])

sc(P2, "2.5 Problemas", "Gestión de problemas",
   "La gestión de problemas reduce la probabilidad y el impacto de las incidencias identificando sus causas.",
   [("Reactiva (recurrentes, graves) y proactiva (tendencias)", "Es reactiva, a partir de incidencias recurrentes o graves, y proactiva, detectando problemas antes de que causen incidencias, analizando tendencias, registros e información de los proveedores."),
    ("Fases: identificación → control del problema → control de errores", "Fases en ITIL cuatro: identificación del problema; control del problema, con el análisis de la causa raíz y la documentación de soluciones provisionales y errores conocidos; y control de errores, hasta su resolución, normalmente con una solicitud de cambio."),
    ("RCA: 5 porqués · Ishikawa · Pareto · Kepner-Tregoe", "Técnicas de análisis de la causa raíz: los cinco porqués, de Toyota; el diagrama de causa efecto o de Ishikawa, en espina de pescado; el análisis de Pareto, pocas causas originan la mayoría; y Kepner Tregoe: qué es y qué no es, dónde, cuándo y cuánto."),
    ("Cambios recientes · CFIA · árbol de fallos · post-mortem sin culpables", "Y más: cronología, análisis de cambios recientes, el análisis de impacto de fallos de componentes, CFIA, el árbol de fallos, la reproducción controlada y la revisión posterior sin culpables, blameless post mortem.")])

sc(P2, "2.6 Seguridad", "Incidentes de seguridad: normativa",
   "Los incidentes de seguridad tienen su propia normativa.",
   [("ENS: art. 25 · op.exp.7 (gestión) · op.exp.9 (registro) · CCN-CERT", "El ENS exige procedimientos de gestión de incidentes: artículo veinticinco, medida op exp siete de gestión de incidentes y op exp nueve de registro, con notificación de los significativos al CCN CERT, que coordina la respuesta en el sector público."),
    ("Guía Nacional de Notificación: niveles bajo → crítico", "La Guía Nacional de Notificación y Gestión de Ciberincidentes clasifica por tipo y por peligrosidad e impacto en niveles bajo, medio, alto, muy alto y crítico."),
    ("CSIRT: CCN-CERT (público) · INCIBE-CERT (privados) · ESPDEF-CERT", "Los CSIRT de referencia: CCN CERT para el sector público, INCIBE CERT para ciudadanos y empresas, y ESPDEF CERT del Mando Conjunto del Ciberespacio para defensa."),
    ("NIS2: alerta 24 h · notificación 72 h · informe final 1 mes", "La directiva NIS dos, que incluye a las Administraciones, marca alerta temprana en veinticuatro horas, notificación en setenta y dos e informe final en un mes. Antes, el real decreto ley doce de dos mil dieciocho y el real decreto cuarenta y tres de dos mil veintiuno."),
    ("RGPD: AEPD en 72 h (art. 33) · interesados (art. 34)", "Y el RGPD: violaciones de datos personales a la AEPD en setenta y dos horas, artículo treinta y tres, y a los interesados si hay alto riesgo, artículo treinta y cuatro.")])

sc(P2, "2.6 Seguridad", "Fases de la respuesta a incidentes",
   "Las fases de la gestión de ciberincidentes, según la guía CCN STIC ochocientos diecisiete y el NIST SP ochocientos sesenta y uno.",
   [("Preparación: CSIRT/SOC, procedimientos, ejercicios", "Preparación: políticas, procedimientos, equipo de respuesta, el CSIRT o el SOC, herramientas, formación y ejercicios."),
    ("Detección y análisis: SIEM, EDR, IDS · clasificar y notificar", "Detección y análisis: a partir del SIEM, el EDR, los IDS e IPS o avisos; se analiza el alcance, se clasifica, se prioriza y se notifica."),
    ("Contención: aislar equipos, bloquear cuentas", "Contención: limitar la extensión aislando equipos infectados y bloqueando cuentas y direcciones maliciosas."),
    ("Erradicación: eliminar la causa y la vulnerabilidad", "Erradicación: eliminar el código dañino y los accesos ilegítimos y corregir las vulnerabilidades explotadas."),
    ("Recuperación: copias limpias · lecciones aprendidas, cadena de custodia", "Recuperación: restaurar desde copias limpias y verificadas, con monitorización reforzada. Y actividades posteriores: lecciones aprendidas, informe y conservación de evidencias con cadena de custodia para el análisis forense.")])

sc(P2, "2.6 Seguridad", "Herramientas del CCN-CERT",
   "Las herramientas del CCN CERT también se preguntan.",
   [("LUCIA: gestión y notificación de ciberincidentes", "LUCIA: listado unificado de coordinación de incidentes y amenazas, para gestionar y notificar ciberincidentes al CCN CERT."),
    ("REYES: intercambio de amenazas (MISP)", "REYES: intercambio de información sobre amenazas, basado en MISP."),
    ("PILAR (riesgos, MAGERIT) · MARTA (malware) · microCLAUDIA (ransomware)", "PILAR: análisis de riesgos con MAGERIT. MARTA: análisis avanzado de código dañino. microCLAUDIA: protección frente al ransomware. Y CARMEN, CLAUDIA e INES, el informe del estado de la seguridad."),
    ("SAT: Sistema de Alerta Temprana · Red Nacional de SOC", "Además, el Sistema de Alerta Temprana, SAT, de la Red SARA y de Internet, y la Red Nacional de SOC.")])

sc(P2, "3.1 Copias: conceptos", "Copia, archivo y replicación",
   "Pasamos a las copias de seguridad, la última línea de defensa frente a la pérdida de datos.",
   [("Copia: versiones anteriores para restaurar", "La copia de seguridad protege frente a la pérdida y permite volver a estados anteriores, con varias versiones. La restauración recupera los datos; la recuperación devuelve el servicio a la normalidad."),
    ("Archivo: mover datos históricos a largo plazo y quitarlos de producción", "El archivo mueve los datos históricos o inactivos a almacenamiento barato a largo plazo y los elimina de producción."),
    ("Replicación y RAID: disponibilidad, NO protegen de borrados ni ransomware", "La replicación y el RAID mantienen copias sincronizadas para la disponibilidad, pero replican también los borrados, la corrupción y el cifrado del ransomware."),
    ("La replicación no sustituye a la copia", "Por eso, la replicación no sustituye a la copia de seguridad.")])

sc(P2, "3.1 Copias: conceptos", "RPO, RTO, MTD y WRT",
   "Los objetivos que fijan la estrategia de copias.",
   [("RPO: pérdida máxima → frecuencia de las copias", "El erre pe o es la máxima pérdida de datos tolerable, en tiempo, y determina la frecuencia de las copias."),
    ("RTO: tiempo máximo → tecnología de restauración", "El erre te o es el tiempo máximo para restablecer el servicio, y determina la tecnología: la cinta es lenta, el disco y las instantáneas son rápidos, y una réplica es casi inmediata."),
    ("MTD: interrupción máxima tolerable (BIA) · WRT: verificar y reanudar", "El eme te de, periodo máximo tolerable de interrupción, sale del análisis de impacto en el negocio. El uve doble erre te es el tiempo para verificar datos y reanudar el trabajo tras la recuperación técnica."),
    ("RTO + WRT ≤ MTD", "Y se cumple que el erre te o más el uve doble erre te debe ser menor o igual que el eme te de."),
    ("Ejemplo: RPO 10 min y RTO 2 h", "Ejemplo: con un erre pe o de diez minutos y un erre te o de dos horas, se pierden como mucho diez minutos de datos y el sistema vuelve en dos horas como máximo. Y también cuentan la retención y la ventana de copia.")])

sc(P2, "3.2 Tipos de copia", "Completa, incremental y diferencial",
   "Los tres tipos básicos, y el bit de archivo de Windows.",
   [("Completa: todo · restauración más simple · borra el bit de archivo", "Completa: copia todos los datos. La restauración es la más sencilla, con una sola copia, pero ocupa más tiempo y espacio. Desactiva el bit de archivo."),
    ("Incremental: desde la última de cualquier tipo · borra el bit", "Incremental: copia lo cambiado desde la última copia de cualquier tipo. Es la más rápida y pequeña, pero restaurar es lo más lento: la completa más todas las incrementales en orden. También desactiva el bit de archivo."),
    ("Diferencial: desde la última completa · NO borra el bit", "Diferencial: copia lo cambiado desde la última completa. Crece cada día, pero restaurar solo necesita la completa y la última diferencial. No desactiva el bit de archivo, y por eso cada diferencial lleva todo lo cambiado desde la completa."),
    ("Fallo el jueves: incremental = 4 copias · diferencial = 2", "Ejemplo: completa el domingo y fallo el jueves. Con incrementales se restauran la completa y las del lunes, martes y miércoles: cuatro copias. Con diferenciales, la completa y la del miércoles: dos.")])

sc(P2, "3.2 Tipos de copia", "Sintética, CDP, espejo e instantáneas",
   "Otros tipos de copia.",
   [("Incremental permanente · completa sintética · incremental inversa", "Incremental permanente: una completa inicial y luego solo incrementales. Completa sintética: se construye en el servidor de copias combinando la completa con las incrementales, sin releer el origen. Incremental inversa: la última siempre es completa y se guardan los cambios hacia atrás."),
    ("Espejo: sin versiones, replica los borrados", "Copia espejo: copia exacta del estado actual, sin versiones; si se borra en el origen, se borra en el espejo."),
    ("CDP: captura continua → cualquier momento, RPO ≈ 0", "Protección continua de datos, CDP: captura todos los cambios en tiempo real y permite volver a cualquier momento, con un erre pe o casi cero."),
    ("Instantáneas: copy-on-write · rápidas, pero NO son copia", "Instantáneas o snapshots: fotos casi instantáneas de un volumen o máquina virtual, con copia en escritura. Restauran muy rápido, pero no son por sí solas una copia de seguridad, porque dependen del almacenamiento original, salvo que se repliquen o sean inmutables."),
    ("Fichero · imagen (bare-metal) · aplicación · VM (CBT)", "Por nivel: de fichero; de imagen, para recuperar un servidor completo sobre hardware vacío, bare metal; de aplicación, con agentes; y de máquinas virtuales a nivel de hipervisor, con el seguimiento de bloques modificados, CBT, y restauración granular o instantánea.")])

sc(P2, "3.2 Tipos de copia", "Coherencia de las copias",
   "Un detalle técnico: la coherencia.",
   [("Crash-consistent: como un apagado de golpe", "Copiar datos en uso sin coordinar con las aplicaciones da copias crash consistent: como si el sistema se hubiera apagado de golpe."),
    ("Application-consistent: VSS congela escrituras y vacía búferes", "Las copias coherentes con la aplicación usan mecanismos como el VSS de Windows, que congela un momento las escrituras y vacía los búferes antes de la instantánea, o los modos de copia en caliente de las bases de datos.")])

sc(P2, "3.3 Soportes", "Cintas, discos y nube",
   "Los soportes y destinos de las copias.",
   [("LTO-9: 18 TB nativos · LTO-10 (2025) ≈ 30 TB · WORM", "Cintas LTO: la LTO nueve tiene dieciocho terabytes nativos, y la LTO diez, de dos mil veinticinco, unos treinta. Hay cartuchos WORM, de una sola escritura, y cifrado por hardware."),
    ("Cinta: barata, +30 años, air gap · lenta y secuencial", "La cinta es barata, dura más de treinta años, consume poco y, fuera de la biblioteca, queda desconectada: el air gap frente al ransomware. Pero es secuencial y lenta al restaurar."),
    ("Disco: rápido · deduplicación (Data Domain, StoreOnce) · VTL · D2D2T", "Disco: copias y restauraciones rápidas, con appliances de deduplicación como Data Domain o StoreOnce, y bibliotecas de cintas virtuales, VTL. La estrategia disco a disco a cinta, D2D2T, combina rapidez y retención."),
    ("Nube (BaaS): S3 Object Lock · ancho de banda, salida, soberanía, CCN-STIC 823", "Nube, backup como servicio: almacenamiento de objetos con inmutabilidad, como S3 Object Lock. Hay que valorar el ancho de banda, los costes de salida, la soberanía de los datos, el cifrado y la certificación ENS del proveedor, guía CCN STIC ochocientos veintitrés."),
    ("Rotación: abuelo-padre-hijo (GFS) · torre de Hanói", "Y la rotación de soportes: abuelo padre hijo, GFS, con copias diarias como hijo, semanales como padre y mensuales como abuelo; y la torre de Hanói.")])

sc(P2, "3.4 Buenas prácticas", "Deduplicación y ransomware",
   "Técnicas y protección frente al ransomware.",
   [("Deduplicación: bloques por hash, ratios 10:1 a 50:1", "La deduplicación guarda una sola copia de cada bloque idéntico, identificado por su hash, y sustituye las repeticiones por referencias. En copias se logran ratios de diez a uno hasta cincuenta a uno."),
    ("En origen (menos red) o destino · en línea o posterior", "Puede hacerse en origen, reduciendo el tráfico, o en destino; en línea o posterior al proceso."),
    ("Primero deduplicar y comprimir, después cifrar", "Orden importante: se comprime y deduplica antes de cifrar, porque los datos cifrados no se pueden deduplicar ni comprimir."),
    ("Inmutables (WORM, hardened repo, Object Lock) · air gap · cyber vault", "Contra el ransomware: copias inmutables, que nadie puede borrar ni modificar durante su retención, ni el administrador, con WORM, repositorios endurecidos u Object Lock; y copias desconectadas o bóvedas aisladas."),
    ("Infraestructura aislada, MFA, cuatro ojos · restauración limpia", "Además: infraestructura de copia aislada y fuera del dominio de producción, doble factor, principio de los cuatro ojos para operaciones destructivas, detección de anomalías y restauración limpia en entorno aislado.")])

sc(P2, "3.4 Buenas prácticas", "Política, pruebas y custodia",
   "La política de copias y las pruebas.",
   [("Política: qué, cuándo (RPO), tipo, dónde, retención, quién", "Una política documentada fija qué se copia según su criticidad, con qué frecuencia según el erre pe o, qué tipo, dónde, cuánto tiempo se retiene, teniendo en cuenta archivos y protección de datos, y quién es responsable."),
    ("Pruebas de restauración periódicas (SureBackup) → RTO real", "Pruebas de restauración periódicas y documentadas, que miden el erre te o real; algunas herramientas las automatizan arrancando máquinas desde la copia, como SureBackup de Veeam. Una copia no probada no garantiza nada."),
    ("Custodia fuera de las instalaciones · transporte cifrado", "Custodia: lugar seguro, copia fuera de las instalaciones a distancia suficiente, inventario y etiquetado de soportes, transporte seguro y destrucción según la CCN STIC trescientos cinco."),
    ("Cifrado con claves custodiadas aparte · acceso restringido", "Cifrado en tránsito y en reposo, con las claves custodiadas aparte, y acceso muy restringido: las copias contienen toda la información."),
    ("SaaS (M365): responsabilidad compartida · OneDrive no es copia", "Y en SaaS como Microsoft trescientos sesenta y cinco, por la responsabilidad compartida, la protección de los datos es del cliente. Sincronizar con OneDrive no es una copia de seguridad.")])

sc(P2, "3.4 Buenas prácticas", "Software de copias y ENS",
   "El software de copias de seguridad.",
   [("Veeam (muy usado en la AGE) · Commvault · NetBackup · Storage Protect", "Corporativo: Veeam Backup and Replication, muy extendido en entornos virtualizados y en la Administración, Commvault, Veritas NetBackup e IBM Storage Protect, antes TSM."),
    ("Rubrik · Cohesity · Bacula/Bareos · rsync, Borg, Restic", "Más: Dell PowerProtect, Rubrik y Cohesity, con inmutabilidad y detección de anomalías, Acronis, Bacula y Bareos de código abierto, Proxmox Backup Server, y utilidades como rsync, Borg, Restic y Duplicati."),
    ("Servidor · agentes · servidores de medios (proxies) · repositorios", "Componentes: servidor de copias, con planificación y catálogo; agentes o integración con hipervisores; servidores de medios o proxies, que mueven los datos; y repositorios de destino."),
    ("ENS mp.info.6 · op.cont · mp.si", "El ENS, en eme pe info seis, exige copias que permitan recuperar los datos, incluida configuración y claves, con las mismas medidas de seguridad que los originales y pruebas de recuperación, además de op punto cont y eme pe punto ese i.")])

sc(P2, "3.5 Continuidad", "DRP, BCP y BIA",
   "Terminamos con la recuperación ante desastres y la continuidad.",
   [("DRP: recuperar los sistemas de TI tras un desastre", "El plan de recuperación ante desastres, de erre pe, recoge los procedimientos para recuperar la infraestructura y los sistemas de TI tras un desastre, en un centro de respaldo o en la nube, dentro del erre te o y el erre pe o."),
    ("BCP: mantener las funciones críticas (personas, procesos, locales)", "El plan de continuidad del negocio, be ce pe, es más amplio: mantener o reanudar las funciones críticas, con personas, procesos, locales y proveedores. El de erre pe forma parte de él."),
    ("BIA: procesos críticos, dependencias, MTD, RTO, RPO", "Se basa en el análisis de impacto en el negocio, be i a: procesos críticos, impacto en el tiempo, dependencias, y los valores de eme te de, erre te o y erre pe o."),
    ("ISO 22301 (certificable) · ISO/IEC 27031 · MBCO / ROL", "Normas: ISO veintidós mil trescientos uno, certificable, e ISO IEC veintisiete mil treinta y uno para las TIC. El nivel mínimo aceptable de recuperación es el ROL, nivel operativo revisado, o en la ISO el MBCO, objetivo mínimo de continuidad."),
    ("ENS: op.cont.1 BIA · .2 plan · .3 pruebas · .4 medios alternativos", "En el ENS: op cont uno, análisis de impacto; op cont dos, plan de continuidad; op cont tres, pruebas periódicas; y op cont cuatro, medios alternativos.")])

sc(P2, "3.5 Continuidad", "Centros de respaldo",
   "Los tipos de centros de respaldo, de más barato a más caro.",
   [("Frío: local sin equipos → RTO de días o semanas", "Centro frío, cold site: local con infraestructura básica pero sin equipos. Barato, con un erre te o de días o semanas."),
    ("Templado: parte de los equipos, sin datos actuales → horas o días", "Centro templado, warm site: parte de los equipos instalados, sin datos actualizados. Erre te o de horas o días."),
    ("Caliente: réplica completa con datos casi en tiempo real → minutos u horas", "Centro caliente, hot site: réplica completa operativa con datos replicados casi en tiempo real. Conmutación en minutos u horas, pero caro."),
    ("Activo-activo (espejo): ambos en producción → RTO y RPO ≈ 0", "Activo activo o centros gemelos: funcionan a la vez repartiendo carga; si uno cae, el otro asume todo sin interrupción apreciable. El más caro."),
    ("Móvil · acuerdos recíprocos · DRaaS en la nube", "Además, centros móviles, acuerdos recíprocos con otras organizaciones, y la recuperación como servicio, de erre a a ese, que replica máquinas a la nube y paga el cómputo solo al activarse.")])

sc(P2, "3.5 Continuidad", "Pruebas del plan",
   "Los planes deben probarse periódicamente, de menos a más realista.",
   [("Lista de comprobación (revisión documental)", "Revisión documental, con lista de comprobación."),
    ("Simulacro de mesa (tabletop)", "Simulacro de mesa, tabletop: se recorre un escenario con los participantes."),
    ("Simulación o prueba estructurada", "Prueba de simulación o estructurada."),
    ("En paralelo: respaldo activo sin parar producción", "Prueba en paralelo: se activan los sistemas de respaldo sin interrumpir producción."),
    ("Interrupción completa: la más realista y arriesgada", "E interrupción completa: se para el centro principal y se conmuta al de respaldo. Es la más realista y la más arriesgada. Tras cada prueba se actualizan los planes y se forma al personal.")])

sc(P2, "Repaso final", "Lo que no puede fallarte en el examen",
   "Cerramos con lo imprescindible.",
   [("Incidencia ≠ problema ≠ error conocido ≠ petición", "Incidencia, interrupción; problema, su causa desconocida; error conocido, causa identificada; petición, algo estándar sin fallo."),
    ("Prioridad = impacto × urgencia · escalado funcional / jerárquico", "Prioridad igual a impacto por urgencia; escalado funcional hacia más conocimiento y jerárquico hacia la dirección."),
    ("SLA (cliente) · OLA (interno) · UC (proveedor)", "ANS con el cliente, OLA interno y UC con el proveedor."),
    ("Incremental: completa + todas · diferencial: completa + última", "Para restaurar: incremental, la completa y todas; diferencial, la completa y la última."),
    ("3-2-1-1-0 · RTO + WRT ≤ MTD · frío < templado < caliente < activo-activo", "La regla tres dos uno uno cero, el erre te o más el uve doble erre te menor o igual que el eme te de, y los centros de respaldo de frío a activo activo. Mucho ánimo.")])

PARTS = {1: P1, 2: P2}

import re as _re
_PH = {'ITIL': 'ítil', 'ITSM': 'i te ese eme', 'CCTA': 'ce ce te a', 'AXELOS': 'axelos', 'SVS': 'ese uve ese', 'CAU': 'cau', 'SPOC': 'ese pe o ce',
       'KEDB': 'ka e de be', 'FCR': 'efe ce erre', 'ACD': 'a ce de', 'IVR': 'i uve erre', 'GLPI': 'ge ele pe i', 'OTRS': 'o te erre ese',
       'CSAT': 'ce sat', 'XLA': 'equis ele a', 'ANS': 'a ene ese', 'SLA': 'ese ele a', 'OLA': 'o ele a', 'UC': 'u ce', 'CFIA': 'ce efe i a',
       'RCA': 'erre ce a', 'CCN': 'ce ce ene', 'CERT': 'cert', 'STIC': 'stic', 'INCIBE': 'incibe', 'ESPDEF': 'espdef', 'CSIRT': 'csirt',
       'NIS': 'nis', 'AEPD': 'a e pe de', 'RGPD': 'erre ge pe de', 'SOC': 'sok', 'SIEM': 'siem', 'EDR': 'e de erre', 'IDS': 'i de ese',
       'IPS': 'i pe ese', 'NIST': 'nist', 'SP': 'ese pe', 'MISP': 'misp', 'SAT': 'sat', 'SARA': 'sara', 'LTO': 'ele te o', 'WORM': 'worm',
       'VTL': 'uve te ele', 'D2D2T': 'de dos de dos te', 'S3': 'ese tres', 'CDP': 'ce de pe', 'CBT': 'ce be te', 'VSS': 'uve ese ese',
       'GFS': 'ge efe ese', 'SaaS': 'saas', 'BaaS': 'baas', 'MFA': 'eme efe a', 'ENS': 'e ene ese', 'ROL': 'rol', 'MBCO': 'eme be ce o',
       'ISO': 'iso', 'IEC': 'i e ce', 'BS': 'be ese', 'COBIT': 'cobit', 'MOF': 'mof', 'SIAM': 'siam', 'ISACA': 'isaca', 'CPD': 'ce pe de',
       'SAI': 'sai', 'UPS': 'u pe ese', 'PDU': 'pe de u', 'CRAC': 'crac', 'CRAH': 'cra', 'ASHRAE': 'ashrae', 'DCIM': 'de ce i eme',
       'BMS': 'be eme ese', 'PUE': 'pe u e', 'RIPCI': 'ripsi', 'REBT': 'erre e be te', 'RITE': 'rite', 'RAEE': 'erre a e e', 'ITAM': 'itam',
       'CMDB': 'ce eme de be', 'RFID': 'erre efe i de', 'SNMP': 'ese ene eme pe', 'RANCID': 'rancid', 'EDR': 'e de erre', 'BIOS': 'bios',
       'UEFI': 'u e efe i', 'RAID': 'raid', 'IPMI': 'i pe eme i', 'CIMC': 'ce i eme ce', 'iLO': 'i lo', 'iDRAC': 'i drac', 'HPE': 'hache pe e',
       'NBD': 'ene be de', 'GMAO': 'ge eme a o', 'DGRCC': 'de ge erre ce ce', 'AMFE': 'amfe', 'SSD': 'ese ese de', 'ECC': 'e ce ce',
       'AIOps': 'a i ops', 'IG': 'i ge', 'FM': 'efe eme', 'CO': 'ce o', 'SARA': 'sara', 'LUCIA': 'lucía', 'REYES': 'reyes', 'PILAR': 'pilar',
       'MAGERIT': 'maguerit', 'MARTA': 'marta', 'CARMEN': 'carmen', 'CLAUDIA': 'claudia', 'INES': 'inés', 'MPS': 'eme pe ese', 'TBW': 'te be uve doble'}
def _ph(t):
    for k, v in _PH.items(): t = _re.sub(r'(?<![\w/])' + _re.escape(k) + r'(?![\w/])', v, t)
    return t
for _P in PARTS.values():
    for _s in _P:
        _s['intro'] = _ph(_s['intro']); _s['items'] = [(a, _ph(b)) for a, b in _s['items']]
