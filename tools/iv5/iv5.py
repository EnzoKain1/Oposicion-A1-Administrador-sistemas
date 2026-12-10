# Guion del tema IV.5: Almacenamiento
TCODE = 'IV.5'; TL1 = 'Almacenamiento: SAN, NAS,'; TL2 = 'RAID y virtualización'
P1 = []; P2 = []
def sc(L, sec, title, intro, items): L.append(dict(sec=sec, title=title, intro=intro, items=items))

# ======================= PARTE 1 =======================
sc(P1, "Tema IV.5", "Almacenamiento",
   "Hola. Vamos con el tema cinco del bloque cuatro: el almacenamiento. Es un tema muy técnico y muy preguntado, sobre todo RAID, SAN, NAS e iSCSI. Lo he dividido en dos vídeos.",
   [("Parte 1: conceptos, dispositivos, tipos y arquitecturas DAS, NAS y SAN", "En esta primera parte veremos los conceptos generales, los dispositivos, los tipos de almacenamiento por bloques, ficheros y objetos, y las arquitecturas DAS, NAS y SAN con Fibre Channel e iSCSI."),
    ("Parte 2: RAID, funciones de las cabinas, gestión y virtualización", "En la segunda, los niveles RAID, las funciones avanzadas de las cabinas, la gestión y la virtualización del almacenamiento, el almacenamiento definido por software y la hiperconvergencia.")])

sc(P1, "1.1 Conceptos", "Jerarquía del almacenamiento",
   "El almacenamiento es el conjunto de dispositivos, sistemas y tecnologías que guardan la información de forma persistente. Es un recurso crítico por el crecimiento de los datos y por requisitos legales, como el archivo electrónico único de la Ley treinta y nueve de dos mil quince.",
   [("Registros → cachés → RAM → memoria persistente", "La jerarquía va de lo más rápido, caro y pequeño a lo más lento, barato y grande: registros del procesador, cachés uno, dos y tres, memoria principal volátil y memoria persistente."),
    ("SSD NVMe → SSD SATA/SAS → HDD", "Después, los SSD NVMe, los SSD SATA o SAS y los discos duros."),
    ("Cintas y archivo en la nube", "Y por último las cintas y el almacenamiento de archivo en la nube."),
    ("1 TB = 10¹² bytes · 1 TiB = 2⁴⁰ bytes", "Ojo con las unidades: un terabyte decimal son diez elevado a doce bytes, el que usan los fabricantes; un tebibyte binario son dos elevado a cuarenta, el que muestran muchos sistemas."),
    ("Capacidad bruta → utilizable (RAID) → efectiva (deduplicación)", "Y con la capacidad: bruta o raw; utilizable, tras el RAID y el formato; y efectiva, tras deduplicar y comprimir.")])

sc(P1, "1.1 Conceptos", "IOPS, throughput y latencia",
   "Las tres métricas de rendimiento del almacenamiento.",
   [("IOPS: operaciones por segundo → cargas aleatorias (BD OLTP, VMs)", "IOPS, operaciones de entrada y salida por segundo: determinantes en cargas aleatorias de bloques pequeños, como bases de datos transaccionales y virtualización."),
    ("Throughput: MB/s → cargas secuenciales (copias, vídeo)", "Throughput o ancho de banda, en megas o gigas por segundo: determinante en cargas secuenciales de bloques grandes, como copias de seguridad, vídeo o análisis de datos."),
    ("Latencia: ms o µs por operación", "Latencia: tiempo de respuesta de cada operación, en milisegundos o microsegundos."),
    ("Perfil de E/S: tamaño, lectura/escritura, aleatorio/secuencial, cola", "Además se valoran disponibilidad, la tasa de errores irrecuperables URE, escalabilidad, coste por giga y por IOPS, consumo y seguridad. Y el perfil de carga, con tamaño de bloque, proporción de lecturas y escrituras, acceso aleatorio o secuencial y profundidad de cola, decide la tecnología.")])

sc(P1, "1.2 Dispositivos", "Discos duros (HDD)",
   "Los discos duros magnéticos tienen platos giratorios y cabezales sobre un brazo móvil.",
   [("Acceso = búsqueda + latencia rotacional + transferencia", "El tiempo de acceso es el tiempo de búsqueda, mover el cabezal a la pista, más la latencia rotacional, esperar al sector, más la transferencia."),
    ("Latencia rotacional media: 7.200 rpm ≈ 4,17 ms · 15.000 rpm = 2 ms", "La latencia rotacional media es media vuelta: a siete mil doscientas revoluciones, unos cuatro coma diecisiete milisegundos; a diez mil, tres; a quince mil, dos."),
    ("75-200 IOPS por disco · +30 TB (SMR, HAMR)", "Dan de setenta y cinco a doscientas IOPS por disco, pero gran capacidad barata: más de treinta terabytes, con grabación SMR de pistas solapadas, peor en escritura aleatoria, o HAMR, asistida por calor."),
    ("SATA 6 Gbit/s · SAS 12/24 Gbit/s doble puerto · NL-SAS", "Interfaces: SATA a seis gigabits, para escritorio y capacidad; SAS a doce o veinticuatro gigabits, empresarial y de doble puerto para redundancia; y NL SAS, mecánica SATA con interfaz SAS."),
    ("Uso: capacidad, datos fríos, copias, archivo", "Hoy se usan para capacidad: datos fríos, copias, archivo y vídeo.")])

sc(P1, "1.2 Dispositivos", "Unidades SSD",
   "Los SSD usan memoria flash NAND, sin partes móviles.",
   [("Latencia de µs · de miles a +1 millón de IOPS", "Ventajas: latencia de decenas o centenas de microsegundos, y de decenas de miles a más de un millón de IOPS en NVMe, con menos consumo."),
    ("Resistencia limitada: TBW y DWPD", "Inconveniente: resistencia limitada a la escritura, medida en TBW, terabytes escritos, o DWPD, escrituras completas del disco por día durante la garantía."),
    ("SLC 1 · MLC 2 · TLC 3 · QLC 4 bits por celda", "Por bits por celda: SLC, uno, la más rápida y duradera; MLC, dos; TLC, tres, la más extendida; QLC, cuatro, más densa y barata pero menos resistente; y PLC, cinco, en desarrollo. Más bits, más capacidad y menos resistencia. La NAND tres D apila más de doscientas capas."),
    ("Wear leveling · garbage collection · over-provisioning · TRIM", "El controlador reparte el desgaste, wear leveling, hace recolección de basura, reserva capacidad oculta u over provisioning, y recibe del sistema el comando TRIM, que le avisa de los bloques libres. Además corrige errores con ECC.")])

sc(P1, "1.2 Dispositivos", "NVMe y NVMe-oF",
   "Las interfaces SATA y SAS, heredadas de los discos, limitan a los SSD.",
   [("NVMe (2011) sobre PCI Express", "NVMe, Non Volatile Memory Express, de dos mil once, es un protocolo diseñado para flash sobre el bus PCI Express."),
    ("64K colas × 64K comandos vs 1 cola de 32 (SATA/AHCI)", "Su paralelismo es enorme: hasta sesenta y cuatro mil colas con sesenta y cuatro mil comandos cada una, frente a una única cola de treinta y dos comandos en SATA con AHCI, o doscientos cincuenta y cuatro en SAS."),
    ("M.2 · U.2 · U.3 · EDSFF (E1.S, E3.S)", "Factores de forma: M punto dos, U punto dos, U punto tres, los EDSFF E uno S y E tres S, y tarjetas PCIe."),
    ("NVMe-oF: sobre FC, RDMA (RoCE) o TCP", "NVMe over Fabrics lleva NVMe por la red: sobre Fibre Channel, sobre RDMA con RoCE o InfiniBand, o sobre TCP, para almacenamiento compartido con latencia casi local."),
    ("Optane (descontinuada 2022) · CXL", "Y la memoria persistente, como Intel Optane, descontinuada en dos mil veintidós, y CXL, interconexión sobre PCIe para memoria compartida.")])

sc(P1, "1.3 Tipos", "Bloques, ficheros y objetos",
   "Tres formas de acceder a los datos.",
   [("Bloques: LBA, el servidor ve un disco (LUN) y crea su sistema de ficheros", "Almacenamiento de bloques: bloques de tamaño fijo direccionados por número, LBA, sin estructura de ficheros. El servidor ve un disco, un volumen o LUN, y crea encima su sistema de ficheros. Es el de mayor rendimiento, para bases de datos y virtualización. Protocolos SCSI, Fibre Channel, iSCSI y NVMe. Arquitecturas DAS y SAN."),
    ("Ficheros: jerarquía de directorios, NFS y SMB → NAS", "Almacenamiento de ficheros: ficheros en una jerarquía de directorios con metadatos. El sistema de ficheros lo gestiona el dispositivo, que lo comparte por red con NFS o SMB. Para carpetas compartidas y trabajo colaborativo. Arquitectura NAS."),
    ("Objetos: datos + metadatos + ID único · espacio plano · buckets", "Almacenamiento de objetos: cada objeto tiene los datos, metadatos ampliables y un identificador único, en un espacio de nombres plano agrupado en contenedores o buckets."),
    ("API HTTP/REST (S3 de facto) · once nueves · erasure coding", "Se accede por API HTTP REST, con PUT, GET y DELETE, y la API S3 de Amazon es el estándar de facto. Escala casi sin límite, es barato y muy duradero gracias a la replicación o la codificación de borrado: Amazon S3 se diseña para once nueves. Admite versionado e inmutabilidad."),
    ("Objetos: más latencia, se sustituyen completos · S3, Ceph, MinIO", "Inconvenientes: más latencia y los objetos se sustituyen completos. Usos: datos no estructurados, copias, archivo y lagos de datos. Productos: S3, Azure Blob, Ceph, MinIO y Swift. Y el almacenamiento unificado ofrece bloques, ficheros y objetos a la vez.")])

sc(P1, "2.1 DAS", "DAS: conexión directa",
   "Pasamos a las arquitecturas. El DAS, Direct Attached Storage, es almacenamiento conectado directamente a un único servidor, por SAS, SATA o USB, sin red intermedia.",
   [("Sencillo, barato, rápido (sin red)", "Ventajas: sencillez, bajo coste y alto rendimiento con baja latencia, sobre todo con NVMe local."),
    ("Islas de almacenamiento · gestión descentralizada", "Inconvenientes: islas de almacenamiento, donde la capacidad libre de un servidor no la aprovecha otro, escalabilidad limitada y gestión descentralizada."),
    ("Si cae el servidor, sus datos son inaccesibles", "Disponibilidad limitada: si cae el servidor, sus datos quedan inaccesibles, y dificulta los clústeres y mover máquinas virtuales."),
    ("Base de la hiperconvergencia y el SDS", "Aun así, es la base de la hiperconvergencia y del almacenamiento definido por software, que agregan los discos locales de varios servidores.")])

sc(P1, "2.2 NAS", "NAS: almacenamiento en red",
   "El NAS, Network Attached Storage, es un dispositivo especializado, con su sistema operativo, discos y sistema de ficheros, conectado a la LAN Ethernet, que comparte ficheros con los clientes. El acceso es a nivel de fichero.",
   [("NFS (Sun, 1984): Unix/Linux · /etc/exports · mount", "NFS, Network File System, de Sun Microsystems en mil novecientos ochenta y cuatro, es el estándar en Unix y Linux. Los recursos se exportan en el servidor, en barra etc barra exports, y se montan en los clientes."),
    ("NFSv3 sin estado · NFSv4 con estado, TCP 2049, Kerberos · 4.1 pNFS", "NFS versión tres, de mil novecientos noventa y cinco, es sin estado, sobre UDP o TCP. La versión cuatro es con estado, solo sobre TCP en el puerto dos mil cuarenta y nueve, con Kerberos y listas de control de acceso. La cuatro punto uno añade pNFS, acceso en paralelo."),
    ("SMB (Microsoft): TCP 445 · CIFS = dialecto de SMB 1.0", "SMB, Server Message Block, de origen IBM y desarrollado por Microsoft, es el estándar en Windows, sobre TCP cuatrocientos cuarenta y cinco. CIFS es el nombre de un dialecto de SMB uno."),
    ("SMB 1.0 inseguro (WannaCry 2017) · SMB 3.0: cifrado, multicanal, Direct", "SMB uno es inseguro, lo explotó WannaCry con EternalBlue en dos mil diecisiete, y debe desactivarse. SMB tres, de Windows Server dos mil doce, trae cifrado, multicanal, SMB Direct sobre RDMA y conmutación transparente. SMB tres punto uno punto uno añade integridad previa a la autenticación, y las recientes AES doscientos cincuenta y seis y SMB sobre QUIC."),
    ("Samba en Linux (incluso controlador de dominio)", "En Linux, Samba implementa SMB, e incluso puede ser controlador de dominio compatible con Active Directory.")])

sc(P1, "2.2 NAS", "Ventajas y tipos de NAS",
   "Ventajas, inconvenientes y variantes del NAS.",
   [("Sencillo, compartición heterogénea, Ethernet existente", "Ventajas: sencillo, comparte ficheros entre muchos usuarios y sistemas heterogéneos, usa la Ethernet existente, coste moderado y gestión centralizada con instantáneas y replicación."),
    ("Rendimiento limitado · red o VLAN dedicada · scale-up", "Inconvenientes: rendimiento limitado por la red y los protocolos, menos adecuado para bases de datos exigentes; compite con el tráfico de la LAN, por lo que se recomienda una red o VLAN dedicada; y los NAS tradicionales escalan en vertical."),
    ("Scale-out NAS: clúster, espacio de nombres único (PowerScale/Isilon)", "El NAS de escalado horizontal forma un clúster con sistema de ficheros distribuido y un espacio de nombres único que crece al añadir nodos: Dell PowerScale, antes Isilon, NetApp ONTAP en clúster, Qumulo o VAST."),
    ("DFS: espacios de nombres y replicación DFS-R", "En Windows Server, el DFS agrupa las carpetas de varios servidores en un espacio de nombres único, con replicación DFS R."),
    ("NetApp ONTAP · Synology · QNAP · TrueNAS (ZFS)", "Productos: NetApp con ONTAP, Dell, HPE, Hitachi, Pure FlashBlade, y para pymes Synology, QNAP y TrueNAS, basado en ZFS.")])

sc(P1, "2.3 SAN", "SAN: red de almacenamiento",
   "La SAN, Storage Area Network, es una red dedicada de alta velocidad que conecta servidores con almacenamiento compartido a nivel de bloque. Los servidores ven los LUN como discos locales y crean en ellos su sistema de ficheros.",
   [("Rendimiento, consolidación, alta disponibilidad, vMotion", "Ventajas: alto rendimiento y baja latencia, consolidación sin islas, alta disponibilidad con rutas redundantes, almacenamiento compartido para clústeres y migración en caliente de máquinas virtuales."),
    ("LAN-free backup · boot from SAN", "Además: funciones avanzadas de las cabinas, copias sin pasar por la LAN, LAN free, y arranque desde la SAN de servidores sin discos."),
    ("Inconvenientes: coste y complejidad", "Inconvenientes: más coste y complejidad, que exige personal especializado, sobre todo con Fibre Channel."),
    ("Iniciadores (HBA) · fabric (switches) · destinos (cabinas)", "Componentes: los servidores o iniciadores, con tarjetas HBA o CNA; la red o fabric, con conmutadores y fibra; y los destinos o targets, las cabinas con dos controladoras redundantes, activo activo o activo pasivo, caché protegida y bandejas de discos.")])

sc(P1, "2.3 SAN", "Fibre Channel",
   "Fibre Channel es la tecnología de red específica para almacenamiento, estandarizada por ANSI en el comité T once.",
   [("Sin pérdidas (créditos buffer-to-buffer) · FCP (SCSI) y FC-NVMe", "Es de alto rendimiento, baja latencia y sin pérdidas, gracias al control de flujo por créditos, buffer to buffer. Transporta SCSI con el protocolo FCP, y NVMe con FC NVMe."),
    ("8, 16, 32, 64, 128 Gbit/s", "Velocidades: uno, dos, cuatro, ocho, dieciséis, treinta y dos, sesenta y cuatro y ciento veintiocho gigabits."),
    ("Punto a punto · FC-AL (126 dispositivos) · switched fabric", "Topologías: punto a punto; bucle arbitrado, FC AL, hasta ciento veintiséis dispositivos, obsoleto; y tejido conmutado, switched fabric, el habitual, con dos tejidos independientes, A y B, para redundancia."),
    ("Capas FC-0 a FC-4", "Capas: FC cero física, FC uno codificación, FC dos tramas y control de flujo, FC tres servicios comunes, y FC cuatro correspondencia con SCSI, NVMe o IP."),
    ("WWN 64 bits (WWNN, WWPN) · FCID 24 bits (FLOGI)", "Identificadores: el WWN, World Wide Name, de sesenta y cuatro bits, como una MAC, con WWNN para el nodo y WWPN para cada puerto; y el FCID, dirección de veinticuatro bits que asigna el conmutador al hacer el fabric login, FLOGI.")])

sc(P1, "2.3 SAN", "Puertos, zonificación y LUN masking",
   "Los puertos y el control de acceso en la SAN.",
   [("N_Port (nodo) · F_Port (switch) · E_Port (ISL entre switches)", "Tipos de puerto: N port, del nodo, servidor o cabina; F port, del conmutador, donde se conecta un N port; y E port, de expansión entre conmutadores, el enlace ISL."),
    ("NPIV: varios WWPN virtuales en un puerto físico", "NPIV permite que un puerto físico de HBA tenga varios WWPN virtuales, por ejemplo uno por máquina virtual. Fabricantes de conmutadores: Brocade, de Broadcom, y Cisco MDS."),
    ("Zoning en el switch: quién se comunica con quién", "La zonificación, zoning, es el control de acceso en los conmutadores: define qué puertos de servidores y cabinas pueden comunicarse, dividiendo el tejido en zonas, por seguridad y estabilidad."),
    ("Hard (por puerto) · soft (por WWN, la habitual) · single initiator", "Puede ser por puerto físico, hard zoning, o por WWN, soft zoning, la habitual porque sigue al dispositivo. Buena práctica: zonas de un único iniciador."),
    ("LUN masking en la cabina: qué servidor ve qué LUN", "El enmascaramiento de LUN, LUN masking, se hace en la cabina: qué servidores, por su WWPN o IQN, ven qué LUN. Complementa la zonificación: una controla la conectividad en la red y el otro el acceso a cada volumen.")])

sc(P1, "2.3 SAN", "Multirruta (MPIO)",
   "La multirruta usa varias rutas físicas redundantes entre servidor y almacenamiento.",
   [("Varias HBA, dos fabrics, dos controladoras", "Varias HBA, dos tejidos, varios puertos y las dos controladoras de la cabina."),
    ("Un único dispositivo para el SO", "El software de multirruta presenta un único dispositivo al sistema operativo."),
    ("Failover y reparto de carga", "Y da conmutación por error si falla una ruta y reparto de la carga entre rutas."),
    ("MPIO (Windows) · DM-Multipath (Linux) · NMP · PowerPath · ALUA", "Implementaciones: MPIO en Windows, DM Multipath en Linux, NMP en VMware y PowerPath de Dell. Con ALUA, la cabina indica qué rutas son óptimas, las que pasan por la controladora propietaria del LUN.")])

sc(P1, "2.3 SAN", "iSCSI",
   "iSCSI, Internet SCSI, RFC tres mil setecientos veinte de dos mil cuatro, actualizado en la siete mil ciento cuarenta y tres, encapsula SCSI sobre TCP IP en el puerto tres mil doscientos sesenta.",
   [("SAN sobre Ethernet (IP SAN): barata, larga distancia", "Permite una SAN sobre Ethernet estándar, una IP SAN: más barata y sencilla que Fibre Channel, con el conocimiento de redes existente, y funciona a larga distancia."),
    ("Latencia TCP → TOE, HBA iSCSI, 10-100 Gbit/s", "Inconvenientes: más latencia y sobrecarga TCP, que se mitiga con tarjetas TOE, HBA iSCSI y redes de diez a cien gigabits."),
    ("Iniciador (servidor) y destino (cabina) · IQN", "El iniciador es el cliente, en el servidor, y el destino o target es el almacenamiento. Se identifican con el nombre IQN, iSCSI Qualified Name: i cu ene, año y mes, dominio invertido y nombre."),
    ("Descubrimiento SendTargets o iSNS · CHAP · IPsec", "Descubrimiento con SendTargets o el servicio iSNS. Seguridad con autenticación CHAP, unidireccional o mutua, IPsec y, sobre todo, red dedicada."),
    ("Red dedicada · jumbo frames MTU 9000 · multirruta, no agregación", "Buenas prácticas: red o VLAN dedicada, tramas gigantes, jumbo frames, con MTU de nueve mil de extremo a extremo, y multirruta en lugar de agregación de enlaces.")])

sc(P1, "2.3 SAN", "FCoE, FCIP y NAS frente a SAN",
   "Otros protocolos y la comparación final.",
   [("FCoE (2009): FC sobre Ethernet sin pérdidas (DCB, PFC) · en desuso", "FCoE, de dos mil nueve, encapsula tramas Fibre Channel directamente en Ethernet, sin TCP IP, sobre Ethernet sin pérdidas con DCB y PFC, convergiendo LAN y SAN con adaptadores CNA. Hoy está en desuso."),
    ("FCIP: túnel entre SAN por IP · NVMe/TCP en auge", "FCIP es un túnel que une dos SAN Fibre Channel por IP, para replicar a distancia. Y NVMe sobre TCP está en auge."),
    ("NAS: ficheros, LAN, FS en el NAS, sencillo", "NAS: acceso por ficheros, NFS o SMB, sobre la LAN Ethernet; el sistema de ficheros está en el NAS; es sencillo y económico, para compartir ficheros."),
    ("SAN: bloques, red dedicada, FS en el servidor, rendimiento", "SAN: acceso por bloques, Fibre Channel, iSCSI o NVMe oF, en red dedicada; el sistema de ficheros está en los servidores; más rendimiento, más coste y complejidad, para bases de datos y virtualización."),
    ("Convergen en las cabinas unificadas", "Hoy ambas convergen en las cabinas unificadas.")])

sc(P1, "Fin de la parte 1", "Repaso de la primera parte",
   "Repasamos.",
   [("IOPS (aleatorio) · throughput (secuencial) · latencia", "IOPS para cargas aleatorias, throughput para secuenciales, y latencia."),
    ("SLC → QLC · TBW/DWPD · TRIM · NVMe 64K colas", "SSD de SLC a QLC, resistencia en TBW y DWPD, TRIM, y NVMe con sesenta y cuatro mil colas."),
    ("Bloques (SAN) · ficheros (NAS) · objetos (S3)", "Bloques en SAN, ficheros en NAS y objetos por API S3."),
    ("NFS 2049 · SMB 445 · iSCSI 3260 · WWN 64 bits", "Puertos: NFS dos mil cuarenta y nueve, SMB cuatrocientos cuarenta y cinco, iSCSI tres mil doscientos sesenta; y el WWN de sesenta y cuatro bits."),
    ("Zoning (switch) · LUN masking (cabina) · MPIO", "Y zonificación en el switch, enmascaramiento en la cabina y multirruta. Nos vemos en la segunda parte.")])

# ======================= PARTE 2 =======================
sc(P2, "Tema IV.5 · Parte 2", "RAID, cabinas y virtualización",
   "Bienvenido a la segunda parte del tema cinco del bloque cuatro.",
   [("3. RAID y funciones de las cabinas", "Empezamos con RAID y las funciones avanzadas de las cabinas."),
    ("4. Gestión, virtualización, SDS e hiperconvergencia", "Y seguimos con la gestión y la virtualización del almacenamiento, el almacenamiento definido por software y la hiperconvergencia.")])

sc(P2, "3.1 RAID", "Qué es RAID",
   "RAID, Redundant Array of Independent Disks, originalmente Inexpensive, lo propusieron Patterson, Gibson y Katz en Berkeley en mil novecientos ochenta y ocho.",
   [("Combina discos en una unidad lógica", "Combina varios discos físicos en una unidad lógica."),
    ("Striping: bandas → rendimiento en paralelo", "Mejora el rendimiento con el reparto en bandas, striping, que permite leer y escribir en paralelo."),
    ("Mirroring o paridad → reconstruir si falla un disco", "Y la disponibilidad con redundancia: duplicación o espejo, mirroring, o paridad, que permiten reconstruir los datos si falla un disco."),
    ("Hardware (controladora con caché y BBU) o software (mdadm, ZFS, LVM)", "Puede ser por hardware, con una controladora dedicada con caché protegida por batería o flash, o por software: mdadm en Linux, Espacios de almacenamiento en Windows, ZFS o LVM.")])

sc(P2, "3.1 RAID", "RAID 0 y RAID 1",
   "Los dos niveles básicos.",
   [("RAID 0: striping sin redundancia · mín. 2 · 100 %", "RAID cero: bandas sin redundancia, mínimo dos discos, cien por cien de capacidad útil y máximo rendimiento."),
    ("RAID 0: sin tolerancia (falla 1 → se pierde todo)", "Pero sin tolerancia a fallos: si falla un disco se pierde todo, y es menos fiable que un solo disco. Para datos temporales."),
    ("RAID 1: espejo · 50 % · buena lectura", "RAID uno: espejo, los datos se duplican en dos discos. Capacidad útil del cincuenta por ciento, buena lectura y escritura como la de un disco."),
    ("RAID 1: tolera 1 fallo · reconstrucción rápida · SO y logs", "Tolera el fallo de un disco, reconstruye rápido y es sencillo, pero caro en capacidad. Para el sistema operativo y los registros de bases de datos.")])

sc(P2, "3.1 RAID", "RAID 2, 3, 4 y 5",
   "Los niveles con paridad.",
   [("RAID 2 (Hamming, bit) · RAID 3 (byte, paridad dedicada): obsoletos", "RAID dos, a nivel de bit con códigos Hamming, y RAID tres, a nivel de byte con disco de paridad dedicado: obsoletos."),
    ("RAID 4: bloque, paridad dedicada → cuello de botella", "RAID cuatro: bloques con disco de paridad dedicado, que es un cuello de botella porque toda escritura actualiza la paridad. Poco usado, salvo NetApp."),
    ("RAID 5: paridad XOR distribuida · mín. 3 · (n−1)/n", "RAID cinco: bloques con paridad distribuida de forma rotativa, calculada con XOR. Mínimo tres discos; capacidad útil n menos uno entre n, se pierde un disco."),
    ("Penalización de escritura 4 · tolera 1 fallo", "Buena lectura, pero penalización de escritura de cuatro operaciones: leer dato y paridad antiguos y escribir dato y paridad nuevos. Tolera un fallo."),
    ("Riesgo en la reconstrucción (URE) → no con discos grandes", "Riesgo: durante la reconstrucción, que en discos grandes dura horas o días, queda sin protección, y un segundo fallo o un error irrecuperable de lectura supone perder los datos. No se recomienda con discos de gran capacidad.")])

sc(P2, "3.1 RAID", "RAID 6, 10 y 01",
   "Doble paridad y niveles anidados.",
   [("RAID 6: doble paridad (P XOR, Q Reed-Solomon) · mín. 4 · (n−2)/n", "RAID seis: doble paridad distribuida, P con XOR y Q con Reed Solomon. Mínimo cuatro discos, capacidad n menos dos entre n."),
    ("RAID 6: tolera 2 fallos · penalización 6 · discos grandes", "Tolera dos fallos simultáneos, con penalización de escritura de seis. Recomendado para discos de gran capacidad."),
    ("RAID 10: bandas sobre espejos · mín. 4 · 50 % · penalización 2", "RAID diez, uno más cero: bandas sobre pares de espejos. Mínimo cuatro discos, cincuenta por ciento útil, rendimiento excelente sin paridad, con penalización de dos, y reconstrucción rápida."),
    ("RAID 10: hasta 1 fallo por espejo · ideal para BD transaccionales", "Tolera al menos un fallo y hasta uno por espejo. Es el recomendado para bases de datos transaccionales y escritura intensiva."),
    ("RAID 01: espejo de bandas, menos tolerante · RAID 50 y 60", "RAID cero uno es un espejo de dos RAID cero: misma capacidad pero menos tolerante, porque un fallo en cada conjunto lo pierde todo; por eso se prefiere el diez. Y RAID cincuenta y sesenta, bandas sobre varios grupos cinco o seis.")])

sc(P2, "3.1 RAID", "Ejemplo con 6 discos de 4 TB",
   "Un cálculo típico de examen: seis discos de cuatro terabytes.",
   [("RAID 0 → 24 TB, sin tolerancia", "RAID cero: veinticuatro terabytes útiles, sin tolerancia."),
    ("RAID 1 / RAID 10 → 12 TB", "RAID uno por pares o RAID diez: doce terabytes."),
    ("RAID 5 → 20 TB, tolera 1", "RAID cinco: veinte terabytes, tolera un fallo."),
    ("RAID 6 → 16 TB, tolera 2", "RAID seis: dieciséis terabytes, tolera dos fallos.")])

sc(P2, "3.1 RAID", "Hot spare, declustered y erasure coding",
   "Más conceptos de RAID.",
   [("Hot spare: disco de reserva que entra solo · global o dedicado", "Disco de reserva, hot spare: instalado y encendido pero sin usar, que la controladora incorpora sola para reconstruir en cuanto falla un disco. Puede ser global o dedicado. Y hot swap es cambiar el disco sin apagar."),
    ("El RAID NO es una copia de seguridad", "El RAID no es una copia de seguridad: protege del fallo físico de discos, pero no de borrados, corrupción, ransomware, fallo de la controladora ni desastres."),
    ("RAID declustered: todos los discos reconstruyen en paralelo", "El RAID distribuido o declustered reparte datos, paridad y reserva entre todos los discos de un gran grupo, así todos reconstruyen en paralelo, mucho más rápido: dRAID de ZFS o RAID dos punto cero más de Huawei."),
    ("Erasure coding k+m: recuperar con cualesquiera k (ej. 8+3)", "La codificación de borrado divide los datos en k fragmentos y añade m de paridad, recuperables con cualesquiera k de los k más m; por ejemplo ocho más tres. Muy eficiente, se usa en almacenamiento distribuido y de objetos."),
    ("RAID-Z (ZFS): sin write hole · checksums contra corrupción silenciosa", "Y RAID Z de ZFS, con una, dos o tres paridades, evita el agujero de escritura del RAID cinco gracias a la copia en escritura, y sus sumas de comprobación detectan la corrupción silenciosa.")])

sc(P2, "3.2 Cabinas", "Thin provisioning y reducción de datos",
   "Funciones avanzadas de las cabinas.",
   [("Thin: capacidad lógica > física, se consume al escribir", "Aprovisionamiento ligero, thin provisioning: el volumen tiene una capacidad lógica mayor que la física reservada, y el espacio se consume a medida que se escribe. Frente al grueso, thick, que reserva todo desde el principio."),
    ("Riesgo: sobresuscripción → monitorizar · UNMAP/TRIM", "Riesgo: la sobresuscripción; si se agota el espacio físico, los volúmenes pueden quedar inaccesibles, así que hay que monitorizar con alertas. Se complementa con la recuperación de espacio UNMAP o TRIM."),
    ("Deduplicación y compresión en línea: 2:1 a 5:1 (más en VDI)", "Deduplicación y compresión en línea en las cabinas all flash, con ratios típicas de dos a uno hasta cinco a uno, mucho más en VDI. Los datos cifrados o ya comprimidos no se reducen."),
    ("Instantáneas y clones (escribibles) · inmutables", "Instantáneas y clones: los clones son copias escribibles, útiles para entornos de pruebas desde datos de producción. Las instantáneas inmutables protegen del ransomware.")])

sc(P2, "3.2 Cabinas", "Replicación entre cabinas",
   "La replicación del almacenamiento entre centros.",
   [("Síncrona: confirma en ambas · RPO 0 · < 100-200 km", "Síncrona: la escritura se confirma solo cuando está en las dos cabinas. RPO cero, pero añade la latencia del enlace, así que se limita a distancias cortas, menos de cien o doscientos kilómetros, con fibra oscura o DWDM."),
    ("Asíncrona: confirma en local, envía después · RPO > 0", "Asíncrona: se confirma en la cabina local y se envía después. Sin límite de distancia ni impacto en latencia, pero con RPO mayor que cero."),
    ("Stretched / metro cluster: activo en dos sitios + testigo", "Clústeres metropolitanos, stretched clusters: el mismo volumen activo en dos ubicaciones con replicación síncrona bidireccional, y un testigo en un tercer sitio para evitar el split brain. Ejemplos: NetApp MetroCluster, IBM HyperSwap o vSAN stretched."),
    ("Tres centros: dos síncronos cercanos + uno asíncrono lejano", "Y topologías en cascada o estrella con tres centros: dos cercanos síncronos y un tercero lejano asíncrono.")])

sc(P2, "3.2 Cabinas", "Tiering, QoS y cifrado",
   "Más funciones.",
   [("Tiering: caliente → SSD · frío → NL-SAS → nube/cinta", "Jerarquización automática o tiering: mueve los datos entre niveles según su frecuencia de acceso: los calientes a SSD, los templados y fríos a discos NL SAS y los de archivo a la nube o cinta. Ejemplos: Dell FAST, IBM Easy Tier o FabricPool de NetApp."),
    ("ILM · HSM (deja un enlace en el origen)", "Relacionado: la gestión del ciclo de vida de la información, ILM, y la gestión jerárquica, HSM, que mueve ficheros poco usados a medios baratos dejando un enlace en el origen."),
    ("QoS: límites de IOPS contra el vecino ruidoso", "Calidad de servicio: límites y garantías de IOPS por volumen o máquina virtual para evitar el vecino ruidoso, noisy neighbour."),
    ("Cifrado: SED (TCG Opal, FIPS 140) · KMIP · borrado criptográfico", "Cifrado en reposo con discos autocifrados, SED, con TCG Opal y certificación FIPS ciento cuarenta, o en la controladora, con claves externas por KMIP. Facilita el borrado criptográfico, y el ENS lo exige en nivel alto, eme pe ese i dos."),
    ("All-flash (AFA): PowerMax, NetApp AFF, Pure, FlashSystem", "Y las cabinas all flash, que han desplazado a las híbridas en producción: Dell PowerMax y PowerStore, NetApp AFF, Pure Storage, HPE Alletra, IBM FlashSystem, Hitachi VSP y Huawei Dorado.")])

sc(P2, "4.1 Gestión", "Administración del almacenamiento",
   "Las funciones del administrador de almacenamiento.",
   [("Aprovisionar: pools con RAID → LUN → masking y zoning", "Planificar capacidad y rendimiento, y aprovisionar: crear pools con el RAID adecuado, crear LUN y recursos compartidos, configurar enmascaramiento y zonificación y asignarlos a servidores."),
    ("Proteger, monitorizar, ajustar, mantener firmware, migrar", "Configurar la protección, monitorizar capacidad, IOPS, latencia y componentes, ajustar el rendimiento, actualizar firmware según matrices de compatibilidad, migrar datos y documentar en la CMDB."),
    ("CloudIQ · Active IQ · InfoSight · Pure1 · API REST", "Herramientas: las consolas de cada fabricante con API REST para automatizar con Ansible o Terraform, y la analítica predictiva en la nube: Dell CloudIQ, NetApp Active IQ, HPE InfoSight o Pure uno."),
    ("SNIA: SMI-S (CIM/WBEM) → Swordfish (Redfish)", "Estándares de la SNIA: SMI S, basado en CIM y WBEM, y su sucesor Swordfish, basado en Redfish con API REST."),
    ("LVM: PV → VG → LV", "Y en los servidores, LVM en Linux: volúmenes físicos, grupos de volúmenes y volúmenes lógicos, redimensionables y con instantáneas.")])

sc(P2, "4.1 Gestión", "Nube y contenedores",
   "Almacenamiento en la nube y en contenedores.",
   [("Bloques: EBS, Managed Disks · ficheros: EFS, Azure Files · objetos: S3, Blob", "En la nube: bloques con Amazon EBS, Azure Managed Disks o Google Persistent Disk; ficheros con EFS, FSx, Azure Files o Filestore; y objetos con S3, Azure Blob o Cloud Storage."),
    ("Clases: estándar → poco frecuente → archivo (Glacier) · ciclo de vida", "Con clases según la frecuencia de acceso, de estándar a archivo, como S3 Glacier o Azure Archive, con recuperación de minutos a horas, y políticas de ciclo de vida que mueven o borran objetos solos."),
    ("Pasarelas híbridas: Storage Gateway, Azure File Sync", "Y pasarelas híbridas como AWS Storage Gateway o Azure File Sync."),
    ("Kubernetes: PV, PVC, StorageClass · CSI", "En Kubernetes: volúmenes persistentes, PersistentVolume y PersistentVolumeClaim, StorageClass para aprovisionamiento dinámico, y la interfaz estándar CSI, con soluciones como Rook, Longhorn o Portworx.")])

sc(P2, "4.2 Virtualización", "Virtualización del almacenamiento",
   "Según la SNIA, la virtualización del almacenamiento abstrae u oculta las funciones internas del almacenamiento respecto de aplicaciones, servidores y red. En la práctica, agrupa la capacidad de varios dispositivos, incluso heterogéneos, en un recurso lógico único del que se asignan volúmenes virtuales.",
   [("Sin islas, gestión central, independencia del fabricante", "Ventajas: aprovecha la capacidad sin islas, centraliza la gestión de almacenamiento heterogéneo e independiza del fabricante."),
    ("Migración transparente y funciones homogéneas", "Permite migrar datos entre cabinas sin interrupción y aplicar las mismas funciones avanzadas incluso a cabinas que no las tienen, además de reutilizar cabinas antiguas."),
    ("Capa extra: posible cuello de botella y SPOF", "Inconvenientes: una capa más de complejidad, posible cuello de botella y punto único de fallo, que se evita con redundancia, y dependencia del fabricante de la virtualización."),
    ("SNIA: qué se virtualiza y dónde", "La taxonomía de la SNIA clasifica qué se virtualiza, bloques, discos, cintas o ficheros, y dónde se hace.")])

sc(P2, "4.2 Virtualización", "Dónde se virtualiza",
   "Los tres lugares donde se puede virtualizar.",
   [("Servidor (host-based): LVM, multirruta, hipervisor", "En el servidor: con el gestor de volúmenes, LVM o Espacios de almacenamiento, la multirruta o el hipervisor. Sencilla y barata, pero limitada a cada servidor."),
    ("Cabina (array-based): pools, LUN virtuales, cabinas externas (Hitachi VSP)", "En la cabina: sus propios pools y LUN virtuales ya son virtualización, e incluso puede virtualizar cabinas externas detrás de ella, como Hitachi VSP. Buen rendimiento pero dependiente del fabricante."),
    ("Red (network-based): appliance o switch inteligente (IBM SVC, DataCore, VPLEX)", "En la red: con appliances o conmutadores inteligentes entre servidores y cabinas. Es la más independiente. Ejemplos: IBM SAN Volume Controller, hoy Storage Virtualize, DataCore SANsymphony y Dell VPLEX."),
    ("En banda (simétrica): datos y metadatos pasan por él · IBM SVC", "En red hay dos modelos. En banda o simétrica: datos y metadatos pasan por el dispositivo. Es sencilla y permite caché, pero puede ser cuello de botella, por eso se monta en clúster. Ejemplo: IBM SVC."),
    ("Fuera de banda (asimétrica): solo metadatos, agente en servidores", "Fuera de banda o asimétrica: el dispositivo solo gestiona los metadatos y los datos van directos; escala mejor pero exige un agente en los servidores. Y la dividida, split path, en conmutadores inteligentes.")])

sc(P2, "4.2 Virtualización", "Ficheros, cintas e hipervisores",
   "Otras formas de virtualización.",
   [("Espacio de nombres global (DFS) · VTL", "De ficheros: espacios de nombres globales, como el DFS, que presentan varios NAS como una estructura y permiten mover ficheros sin cambiar rutas. De cintas: las VTL, discos que emulan bibliotecas de cintas."),
    ("Discos virtuales: VMDK · VHDX · QCOW2", "En los hipervisores, las máquinas ven discos virtuales: VMDK en VMware, VHD o VHDX en Hyper V y QCOW dos en KVM."),
    ("Datastores: VMFS, NFS, vSAN · Hyper-V: CSV, SMB 3", "Guardados en almacenes de datos: VMFS sobre LUN de SAN, NFS o vSAN en VMware; y CSV o recursos SMB tres en Hyper V."),
    ("Storage vMotion · Storage I/O Control · vVols (SPBM)", "Con funciones como Storage vMotion, que mueve los discos sin parar la máquina, Storage I O Control, y los vVols con gestión basada en políticas, donde la cabina gestiona cada disco virtual como objeto.")])

sc(P2, "4.2 Virtualización", "Almacenamiento definido por software",
   "El almacenamiento definido por software, SDS, desacopla el software de almacenamiento del hardware y lo ejecuta en servidores estándar con discos locales que forman un clúster distribuido, escalable en horizontal y gestionado por políticas y API.",
   [("Hardware estándar, escalable, flexible, automatizable", "Ventajas: hardware estándar más barato, escalabilidad, flexibilidad, automatización e independencia del hardware."),
    ("Ceph: RBD (bloques), CephFS (ficheros), RGW (objetos S3) · RADOS, CRUSH", "Ceph, de código abierto, ofrece bloques con RBD, ficheros con CephFS y objetos compatibles con S3 con RGW, sobre el almacén distribuido RADOS y el algoritmo CRUSH, sin punto central. Es la base de muchas nubes privadas con OpenStack."),
    ("vSAN · Storage Spaces Direct · Nutanix · GlusterFS · MinIO", "Otros: VMware vSAN, Microsoft Storage Spaces Direct, Nutanix, DataCore, GlusterFS, cuyo soporte comercial terminó Red Hat en dos mil veinticuatro, y MinIO para objetos."),
    ("Paralelos: IBM Storage Scale (GPFS), Lustre · HDFS", "Y sistemas de ficheros paralelos para HPC e IA: IBM Storage Scale, antes GPFS, y Lustre; además de HDFS de Hadoop.")])

sc(P2, "4.2 Virtualización", "Hiperconvergencia",
   "La infraestructura hiperconvergente, HCI, integra en cada nodo el cómputo con el hipervisor, el almacenamiento definido por software y a veces la red, gestionados desde una única consola.",
   [("Nodos = cómputo + almacenamiento · escala añadiendo nodos", "Los discos locales de todos los nodos forman un almacén compartido, protegido por replicación o codificación de borrado, y se escala añadiendo nodos."),
    ("Simple, sin SAN · VDI, sedes remotas, nube privada", "Ventajas: simplicidad sin SAN ni cabinas, despliegue sencillo y crecimiento gradual. Muy usada en VDI, sedes remotas y nubes privadas."),
    ("Cómputo y almacenamiento crecen juntos → HCI desagregada", "Inconveniente: cómputo y almacenamiento crecen juntos; si solo hace falta capacidad, hay que comprar nodos completos. Lo mitigan la HCI desagregada o los nodos solo de almacenamiento."),
    ("Nutanix (AHV) · vSAN (VxRail) · Azure Local · Proxmox + Ceph", "Ejemplos: Nutanix con su hipervisor AHV, VMware vSAN con los appliances Dell VxRail, Microsoft Azure Local, antes Azure Stack HCI, HPE SimpliVity y Proxmox VE con Ceph."),
    ("Convergente (CI): componentes separados certificados (FlexPod, VxBlock)", "Frente a la infraestructura convergente, CI: conjuntos preintegrados y certificados de servidores, red y cabina SAN independientes, vendidos como una unidad, como FlexPod de Cisco y NetApp o VxBlock.")])

sc(P2, "Repaso final", "Lo que no puede fallarte en el examen",
   "Cerramos con lo imprescindible.",
   [("RAID 5: n−1, mín 3, pen. 4 · RAID 6: n−2, mín 4, pen. 6", "RAID cinco: n menos uno, mínimo tres, penalización cuatro. RAID seis: n menos dos, mínimo cuatro, penalización seis."),
    ("RAID 10: 50 %, mín 4, BD · RAID ≠ copia de seguridad", "RAID diez: cincuenta por ciento, mínimo cuatro, ideal para bases de datos. Y el RAID no es una copia."),
    ("Thin: vigilar la sobresuscripción · síncrona RPO 0 corta distancia", "Thin provisioning con vigilancia de la sobresuscripción, y replicación síncrona con RPO cero a corta distancia."),
    ("Virtualización: servidor, cabina o red (en banda / fuera de banda)", "Virtualización en el servidor, la cabina o la red, en banda o fuera de banda."),
    ("SDS (Ceph) · HCI (Nutanix, vSAN) vs CI (FlexPod)", "Y SDS con Ceph, HCI con Nutanix o vSAN, frente a la convergente con FlexPod. Mucho ánimo.")])

PARTS = {1: P1, 2: P2}

import re as _re
_PH = {'SSD': 'ese ese de', 'HDD': 'hache de de', 'NVMe-oF': 'ene uve eme e sobre fabrics', 'NVMe': 'ene uve eme e', 'SATA': 'sata', 'SAS': 'sas',
       'NL SAS': 'ene ele sas', 'RAM': 'ram', 'IOPS': 'i ops', 'TB': 'tera', 'TBW': 'te be uve doble', 'DWPD': 'de uve doble pe de', 'SLC': 'ese ele ce',
       'MLC': 'eme ele ce', 'TLC': 'te ele ce', 'QLC': 'cu ele ce', 'PLC': 'pe ele ce', 'NAND': 'nand', 'TRIM': 'trim', 'ECC': 'e ce ce', 'SMR': 'ese eme erre',
       'HAMR': 'hamr', 'URE': 'u erre e', 'AHCI': 'a hache ce i', 'PCIe': 'pe ce i e', 'EDSFF': 'e de ese efe efe', 'RDMA': 'erre de eme a', 'RoCE': 'rocky',
       'TCP': 'te ce pe', 'UDP': 'u de pe', 'IP': 'i pe', 'CXL': 'ce equis ele', 'LBA': 'ele be a', 'LUN': 'lun', 'SCSI': 'escasi', 'iSCSI': 'i escasi',
       'NFS': 'ene efe ese', 'SMB': 'ese eme be', 'CIFS': 'cifs', 'NAS': 'nas', 'SAN': 'san', 'DAS': 'das', 'API': 'api', 'HTTP': 'hache te te pe',
       'REST': 'rest', 'S3': 'ese tres', 'USB': 'u ese be', 'LAN': 'lan', 'VLAN': 'uve lan', 'pNFS': 'pe ene efe ese', 'QUIC': 'quic', 'AES': 'a e ese',
       'DFS': 'de efe ese', 'DFS-R': 'de efe ese erre', 'ZFS': 'zeta efe ese', 'HBA': 'hache be a', 'CNA': 'ce ene a', 'ANSI': 'ansi', 'FCP': 'efe ce pe',
       'FC': 'efe ce', 'WWN': 'uve doble uve doble ene', 'WWNN': 'uve doble uve doble ene ene', 'WWPN': 'uve doble uve doble pe ene', 'FCID': 'efe ce i de',
       'FLOGI': 'flogi', 'ISL': 'i ese ele', 'NPIV': 'ene pe i uve', 'MDS': 'eme de ese', 'IQN': 'i cu ene', 'MPIO': 'eme pe i o', 'NMP': 'ene eme pe',
       'ALUA': 'alúa', 'TOE': 'toe', 'iSNS': 'i ese ene ese', 'CHAP': 'chap', 'IPsec': 'i pe sec', 'MTU': 'eme te u', 'FCoE': 'efe ce o e', 'DCB': 'de ce be',
       'PFC': 'pe efe ce', 'FCIP': 'efe ce i pe', 'RAID': 'raid', 'XOR': 'xor', 'BBU': 'be be u', 'LVM': 'ele uve eme', 'RPO': 'erre pe o', 'DWDM': 'de uve doble de eme',
       'VDI': 'uve de i', 'ILM': 'i ele eme', 'HSM': 'hache ese eme', 'QoS': 'cu o ese', 'SED': 'sed', 'TCG': 'te ce ge', 'FIPS': 'fips', 'KMIP': 'kmip',
       'ENS': 'e ene ese', 'CMDB': 'ce eme de be', 'SNIA': 'snia', 'CIM': 'cim', 'WBEM': 'uve doble bem', 'EBS': 'e be ese', 'EFS': 'e efe ese', 'FSx': 'efe ese equis',
       'PV': 'pe uve', 'PVC': 'pe uve ce', 'CSI': 'ce ese i', 'SVC': 'ese uve ce', 'SPOF': 'spof', 'VTL': 'uve te ele', 'VMDK': 'uve eme de ka', 'VHD': 'uve hache de',
       'VHDX': 'uve hache de equis', 'QCOW': 'qcow', 'KVM': 'ka uve eme', 'VMFS': 'uve eme efe ese', 'CSV': 'ce ese uve', 'SDS': 'ese de ese', 'RBD': 'erre be de',
       'RGW': 'erre ge uve doble', 'RADOS': 'rados', 'CRUSH': 'crash', 'GPFS': 'ge pe efe ese', 'HDFS': 'hache de efe ese', 'HPC': 'hache pe ce', 'IA': 'i a',
       'HCI': 'hache ce i', 'AHV': 'a hache uve', 'CI': 'ce i', 'VSP': 'uve ese pe', 'GlusterFS': 'gluster efe ese', 'CephFS': 'ceph efe ese', 'MinIO': 'min io',
       'VxRail': 'uve equis rail', 'VxBlock': 'uve equis block', 'VPLEX': 'uve plex', 'OpenStack': 'open stack', 'OLTP': 'o ele te pe', 'PMEM': 'pe mem',
       'WannaCry': 'wanna crai', 'ONTAP': 'ontap', 'AFF': 'a efe efe', 'ASA': 'a ese a', 'PUT': 'put', 'GET': 'guet', 'DELETE': 'delit'}
def _ph(t):
    for k in sorted(_PH, key=len, reverse=True): t = _re.sub(r'(?<![\w/])' + _re.escape(k) + r'(?![\w/])', _PH[k], t)
    return t
for _P in PARTS.values():
    for _s in _P:
        _s['intro'] = _ph(_s['intro']); _s['items'] = [(a, _ph(b)) for a, b in _s['items']]
