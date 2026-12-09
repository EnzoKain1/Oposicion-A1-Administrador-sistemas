# Guion del vídeo IV.1. Cada escena: sección, título, intro narrada y puntos (texto en pantalla, narración).
# En la narración, las siglas se escriben como se pronuncian.
S = []
def sc(sec, title, intro, items):
    S.append(dict(sec=sec, title=title, intro=intro, items=items))

sc("Tema IV.1", "Administración del sistema operativo y del software de base",
   "Hola. En este vídeo repasamos el tema uno del bloque cuatro: la administración del sistema operativo y del software de base. Es un tema muy práctico, y en el examen caen sobre todo órdenes, ficheros, permisos y conceptos de Active Directory. Vamos por partes.",
   [("1. El sistema operativo y el software de base", "Primero, qué es el sistema operativo y el software de base, cómo se estructura y qué funciones cumple."),
    ("2. Administración del sistema operativo", "Después, la administración del sistema: arranque, usuarios, permisos, almacenamiento, paquetes, procesos, automatización, directorio y bastionado."),
    ("3. Administración del software de base", "Y por último, el resto del software de base: servidores web y de aplicaciones, middleware, ciclo de vida y licencias.")])

sc("1.1 Conceptos", "Software de base",
   "El software de base, o software de sistema, es el conjunto de programas que controlan y gestionan el hardware y ofrecen una plataforma sobre la que se ejecutan las aplicaciones. Hace de intermediario entre las aplicaciones y la máquina.",
   [("Sistema operativo, drivers y firmware (BIOS/UEFI)", "Incluye el sistema operativo, los controladores de dispositivos y el firmware, es decir, la bios o la u e efe i."),
    ("Traductores: compiladores, intérpretes, enlazadores", "También los traductores: compiladores, intérpretes, ensambladores y enlazadores."),
    ("Entornos de ejecución: JVM, CLR", "Los entornos de ejecución, como la máquina virtual de Java o el ce ele erre de punto net."),
    ("Middleware, SGBD, hipervisores, contenedores", "Y el middleware, los sistemas gestores de bases de datos, los hipervisores, las plataformas de contenedores y el software de seguridad, copias y monitorización.")])

sc("1.1 Conceptos", "El sistema operativo: dos visiones",
   "El sistema operativo gestiona los recursos del hardware, es decir, el procesador, la memoria, la entrada y salida y el almacenamiento, y ofrece servicios comunes a los programas. Se puede ver de dos formas.",
   [("Máquina extendida (visión descendente)", "Como máquina extendida o virtual, en visión descendente: oculta la complejidad del hardware y ofrece abstracciones sencillas, como ficheros en lugar de sectores, o procesos en lugar de instrucciones."),
    ("Gestor de recursos (visión ascendente)", "Y como gestor de recursos, en visión ascendente: reparte de forma ordenada, eficiente y segura los recursos entre los programas que compiten por ellos. Multiplexa en el tiempo, como la CPU, y en el espacio, como la memoria o el disco."),
    ("Objetivos: comodidad, eficiencia, evolución", "Sus objetivos clásicos son la comodidad, la eficiencia y la capacidad de evolución, junto con la fiabilidad, la seguridad y la protección.")])

sc("1.2 Estructura", "Núcleo, modos y llamadas al sistema",
   "La parte central del sistema operativo es el núcleo, o kernel.",
   [("Núcleo en modo privilegiado (anillo 0)", "El núcleo se ejecuta en modo privilegiado, o modo núcleo, con acceso completo al hardware. En x ochenta y seis corresponde al anillo cero."),
    ("Aplicaciones en modo usuario (anillo 3)", "Las aplicaciones se ejecutan en modo usuario, con acceso restringido, en el anillo tres."),
    ("Llamadas al sistema: open, read, write, fork, exec", "Para pedir servicios al núcleo usan las llamadas al sistema, como open, read, write, fork o exec en Unix, o la a pe i Win treinta y dos en Windows. Provocan un cambio controlado al modo núcleo mediante una interrupción software o una instrucción especial.")])

sc("1.2 Estructura", "Arquitecturas del núcleo",
   "Hay varias arquitecturas de núcleo, y es una pregunta típica de examen.",
   [("Monolítico: Unix clásico, Linux (modular)", "Monolítico: todo el sistema se ejecuta como un único programa en modo núcleo. Es eficiente, pero un fallo puede tumbar todo. Linux es monolítico modular: carga y descarga módulos en caliente con modprobe, lsmod y rmmod."),
    ("Micronúcleo: Mach, MINIX 3, QNX, L4", "Micronúcleo: el núcleo solo tiene lo mínimo, procesos, memoria y comunicación entre procesos, y el resto se ejecuta como servidores en modo usuario. Es más fiable y modular, pero más lento. Ejemplos: Mach, Minix tres, Q N X y ele cuatro."),
    ("Híbrido: Windows NT, XNU (macOS)", "Híbrido: estructura de micronúcleo, pero con muchos servicios en modo núcleo por rendimiento. Es el caso de Windows ene te y de equis ene u, el núcleo de macOS."),
    ("Exonúcleo y unikernels", "Y existen además los exonúcleos y los unikernels, que compilan juntos la aplicación y un núcleo mínimo para la nube.")])

sc("1.2 Estructura", "Otros componentes",
   "Además del núcleo, el sistema tiene otros componentes.",
   [("Shell: bash, zsh · cmd.exe, PowerShell", "El intérprete de órdenes o shell: bash, zeta ese hache o ese hache en Unix; y cmd punto exe o PowerShell en Windows."),
    ("GUI: GNOME, KDE Plasma, Xfce · X11 / Wayland", "La interfaz gráfica: en Linux, los entornos GNOME, KDE Plasma o Xfce, sobre los servidores gráficos X once o Wayland."),
    ("Bibliotecas (glibc), demonios, drivers", "Las bibliotecas del sistema, como la glibc; los servicios o demonios en segundo plano; los controladores y las utilidades."),
    ("Ojo: GTK y Qt son bibliotecas; twm, i3, KWin son gestores de ventanas", "Ojo a una trampa de examen: GTK y Qt son bibliotecas gráficas; GNOME y KDE son entornos de escritorio; y twm, fvwm, Openbox, i3, Mutter o KWin son gestores de ventanas.")])

sc("1.3 Funciones", "Gestión de procesos",
   "La primera función es la gestión de procesos.",
   [("Proceso = programa en ejecución (BCP/PCB)", "Un proceso es un programa en ejecución, con su espacio de direcciones, sus recursos y su estado, que el sistema guarda en el bloque de control del proceso, con el identificador o pid, el contador de programa, los registros y la prioridad."),
    ("Hilo: comparte memoria con su proceso", "Un hilo es la unidad básica de ejecución dentro de un proceso. Comparte el espacio de direcciones con los demás hilos, así que es más ligero de crear y de conmutar."),
    ("Estados: nuevo, listo, ejecución, bloqueado, terminado", "Los estados de un proceso son: nuevo, listo, en ejecución, bloqueado y terminado. También suspendido y, en Unix, zombi."),
    ("Zombi: terminado, el padre no recoge su estado", "Un proceso zombi es el que ha terminado pero cuyo padre aún no ha recogido su estado de salida.")])

sc("1.3 Funciones", "Planificación de la CPU",
   "El planificador decide qué proceso listo se ejecuta.",
   [("FCFS · SJF (óptimo en espera media) · SRTF", "Algoritmos: FCFS, primero en llegar primero en ser servido. SJF, el trabajo más corto primero, óptimo en tiempo medio de espera pero que exige conocer la duración. Y SRTF, su versión expropiativa."),
    ("Prioridades: inanición → envejecimiento", "Por prioridades, con riesgo de inanición, que se evita con el envejecimiento."),
    ("Round Robin (cuanto) · colas multinivel", "Turno rotatorio o Round Robin, con un cuanto de tiempo, adecuado para tiempo compartido. Y colas multinivel, con o sin realimentación."),
    ("Linux: CFS (2007) → EEVDF (6.6, 2023)", "Linux usó el planificador CFS desde dos mil siete, sustituido por EEVDF en la versión seis punto seis, en dos mil veintitrés. Windows usa prioridades expropiativas con treinta y dos niveles.")])

sc("1.3 Funciones", "Sincronización e interbloqueos",
   "Los procesos se comunican y se sincronizan.",
   [("IPC: pipes, señales, colas, memoria compartida, sockets", "Mecanismos de comunicación entre procesos: tuberías, señales, colas de mensajes, memoria compartida y sockets."),
    ("Semáforos (Dijkstra), mutex, monitores", "Para sincronizar: semáforos, propuestos por Dijkstra, mutex, monitores y variables de condición."),
    ("Interbloqueo: condiciones de Coffman", "Los interbloqueos aparecen cuando se dan las cuatro condiciones de Coffman: exclusión mutua, retención y espera, no expropiación y espera circular."),
    ("Prevención, evitación (banquero), detección", "Se tratan con prevención, evitación, por ejemplo con el algoritmo del banquero, o detección y recuperación.")])

sc("1.3 Funciones", "Gestión de la memoria",
   "La segunda gran función es la gestión de la memoria.",
   [("Memoria virtual: swap / pagefile.sys", "La memoria virtual permite ejecutar procesos que no caben en la memoria física, usando el disco: el área de intercambio o swap en Linux, y el fichero de paginación pagefile punto sys en Windows."),
    ("Paginación: marcos de 4 KB, tabla de páginas", "Con paginación, la memoria se divide en marcos de tamaño fijo, normalmente de cuatro kilobytes, y los procesos en páginas. La tabla de páginas traduce direcciones virtuales a físicas."),
    ("MMU + TLB · fallo de página", "Lo hace la eme eme u, la unidad de gestión de memoria, con ayuda de la te ele be, la caché de traducciones. Si la página no está en memoria, se produce un fallo de página."),
    ("Reemplazo: óptimo, FIFO (Belady), LRU, reloj", "Algoritmos de reemplazo: óptimo, FIFO, que sufre la anomalía de Belady, LRU, la menos usada recientemente, y el reloj o segunda oportunidad."),
    ("Thrashing: más tiempo paginando que ejecutando", "Y la hiperpaginación o thrashing, cuando el sistema pasa más tiempo paginando que ejecutando.")])

sc("1.3 Funciones", "Ficheros, E/S y seguridad",
   "El sistema operativo gestiona también los ficheros, la entrada y salida y la seguridad.",
   [("Ficheros: árbol, metadatos, i-nodos, journaling", "Ficheros: organización jerárquica en directorios, metadatos como propietario y permisos, asignación contigua, enlazada o indexada, como los i-nodos de Unix, y fiabilidad con journaling."),
    ("E/S: programada, por interrupciones, DMA", "Entrada y salida: programada o por sondeo, por interrupciones y por acceso directo a memoria, de eme a."),
    ("Buffering, caché, spooling", "Además usa buffering, caché y spooling, como las colas de impresión."),
    ("Disco: FCFS, SSTF, SCAN (ascensor), C-SCAN, LOOK", "La planificación del disco usa algoritmos como FCFS, SSTF, SCAN o del ascensor, C-SCAN y LOOK, poco relevantes en los discos SSD."),
    ("Protección, red, contabilidad, interfaz", "Y protección y seguridad, gestión de la red, contabilidad de recursos e interfaz de usuario.")])

sc("1.4 Tipos", "Tipos de sistemas operativos",
   "Los sistemas operativos se clasifican según varios criterios.",
   [("Usuarios: mono / multiusuario · Tareas: mono / multitarea", "Por usuarios, monousuario o multiusuario. Por tareas, monotarea, como MS-DOS, o multitarea."),
    ("Procesadores: SMP (simétrico) / AMP", "Por procesadores, monoprocesador o multiprocesador, simétrico, ese eme pe, o asimétrico."),
    ("Respuesta: lotes, tiempo compartido, tiempo real", "Por tiempo de respuesta: por lotes, de tiempo compartido o de tiempo real."),
    ("Tiempo real duro / blando: VxWorks, QNX, FreeRTOS", "En tiempo real duro, incumplir un plazo es un fallo crítico, como en el control de vuelo; en el blando, no. Ejemplos: VxWorks, Q N X, FreeRTOS, y Linux con PREEMPT_RT, integrado en el núcleo en dos mil veinticuatro."),
    ("Centralizados, de red, distribuidos · mainframe z/OS", "Por distribución: centralizados, de red o distribuidos. Y por uso: servidor, escritorio, móviles como Android e iOS, empotrados y mainframe, como IBM zeta O ese.")])

sc("1.5 Principales SO", "Familia Unix",
   "Veamos los principales sistemas operativos, empezando por Unix.",
   [("Thompson y Ritchie, Bell Labs, 1969 · en C en 1973", "Unix lo crearon Ken Thompson y Dennis Ritchie en los Bell Labs de AT and T en mil novecientos sesenta y nueve. Se reescribió en C en mil novecientos setenta y tres, lo que lo hizo portable."),
    ("Filosofía: herramientas pequeñas + tuberías", "Su filosofía: herramientas pequeñas que hacen una sola cosa bien y se combinan con tuberías. Y todo es un fichero."),
    ("Ramas System V y BSD · AIX, HP-UX, Solaris, macOS", "Tiene dos ramas, System cinco y BSD. Unix comerciales: AIX de IBM, HP-UX, Solaris de Oracle y macOS, certificado UNIX cero tres. BSD libres: FreeBSD, OpenBSD y NetBSD."),
    ("POSIX = IEEE 1003 · Single UNIX Specification", "Los estándares son POSIX, que es el IEEE mil tres, y la Single UNIX Specification, de The Open Group, dueño de la marca UNIX.")])

sc("1.5 Principales SO", "GNU/Linux",
   "Linux es el sistema dominante en servidores y nube.",
   [("Linus Torvalds, 1991 · GPL v2", "El núcleo Linux lo creó Linus Torvalds en mil novecientos noventa y uno, inspirado en MINIX, con licencia GNU GPL versión dos."),
    ("+ proyecto GNU (Stallman, 1983) = GNU/Linux", "Junto con las herramientas del proyecto GNU de Richard Stallman, de mil novecientos ochenta y tres, como GCC, glibc o bash, forma GNU barra Linux."),
    ("Los 500 superordenadores del TOP500 usan Linux", "Es libre, multiusuario, multitarea y multiplataforma. Todos los quinientos superordenadores más potentes usan Linux, y domina en servidores, nube, contenedores, Android y empotrados."),
    ("Versiones estables y LTS en kernel.org", "Las versiones del núcleo se publican en kernel punto org, estables y de soporte a largo plazo, LTS.")])

sc("1.5 Principales SO", "Distribuciones Linux",
   "Una distribución es el núcleo más las herramientas, el gestor de paquetes, el instalador y la configuración.",
   [("Red Hat: RHEL (10 años) · Fedora · CentOS Stream", "Familia Red Hat: RHEL, comercial, con diez años de soporte por versión, hasta RHEL diez, de dos mil veinticinco. Fedora es la comunitaria y CentOS Stream la rama de desarrollo de RHEL."),
    ("Clones de RHEL: Rocky Linux, AlmaLinux, Oracle Linux", "El CentOS clásico terminó en dos mil veintiuno y dos mil veinticuatro. Los clones gratuitos compatibles son Rocky Linux y AlmaLinux, además de Oracle Linux."),
    ("Debian · Ubuntu LTS cada 2 años (5 años soporte)", "Familia Debian: Debian, comunitaria y muy estable; Ubuntu, de Canonical, con versiones LTS cada dos años y cinco de soporte estándar; y Linux Mint."),
    ("SUSE: SLES, openSUSE · Arch, Alpine, Gentoo", "Familia SUSE: SLES y openSUSE. Y otras: Arch, de actualización continua; Alpine, mínima y base de muchas imágenes de contenedores; y Gentoo."),
    ("Autonómicas: LliureX, Guadalinex", "En la Administración se usan RHEL y derivados, Ubuntu y Debian, y ha habido distribuciones autonómicas como LliureX en la Comunitat Valenciana o Guadalinex en Andalucía.")])

sc("1.5 Principales SO", "Microsoft Windows",
   "Windows domina en los escritorios y está muy extendido en los servidores.",
   [("Línea NT (1993, Dave Cutler): núcleo híbrido, NTFS", "Todas las versiones actuales vienen de la línea Windows ene te, de mil novecientos noventa y tres, diseñada por Dave Cutler: núcleo híbrido, multiusuario y con NTFS."),
    ("Windows 10: fin de soporte 14/10/2025 (ESU)", "Windows diez terminó su soporte el catorce de octubre de dos mil veinticinco, con actualizaciones ampliadas de pago mediante el programa ESU."),
    ("Windows 11 (2021): TPM 2.0 y arranque seguro", "Windows once, de dos mil veintiuno, exige te pe eme dos punto cero, arranque seguro y procesadores recientes."),
    ("Server 2016 · 2019 · 2022 · 2025 (LTSC 5+5 años)", "Windows Server: dos mil doce ya sin soporte desde octubre de dos mil veintitrés; dos mil dieciséis, diecinueve, veintidós y veinticinco, con cinco años de soporte estándar y cinco ampliado."),
    ("Ediciones Standard / Datacenter · Server Core", "Ediciones Standard y Datacenter, esta con virtualización ilimitada. Y la instalación Server Core, sin interfaz gráfica: menos superficie de ataque y menos parches.")])

sc("2.1 El administrador", "Funciones del administrador de sistemas",
   "Pasamos a la administración. El administrador de sistemas, o sysadmin, es responsable de la instalación, configuración, mantenimiento, disponibilidad, rendimiento y seguridad de los sistemas.",
   [("Instalación, configuración y NTP", "Instala y configura el sistema: particiones, sistemas de ficheros, red, zona horaria y sincronización con ene te pe."),
    ("Usuarios, grupos, permisos, almacenamiento", "Gestiona usuarios, grupos y permisos, y el almacenamiento y los sistemas de ficheros."),
    ("Software y parches · procesos, servicios, tareas", "Gestiona el software y los parches de seguridad, los procesos, los servicios y las tareas programadas."),
    ("Monitorización, copias, seguridad (ENS)", "Supervisa el rendimiento y los registros, hace copias de seguridad y asegura el sistema: bastionado, cortafuegos, antivirus, auditoría y cumplimiento del ENS."),
    ("Automatización: bash, PowerShell, Ansible, GPO", "Y automatiza con scripts en bash, PowerShell o Python, y con herramientas de gestión de la configuración como Ansible, Puppet, Chef, ge pe o o Intune.")])

sc("2.2 Instalación y arranque", "Instalación",
   "La instalación hay que planificarla: requisitos de hardware, tipo de instalación, particionado, sistema de ficheros y paquetes, siempre con una instalación mínima por seguridad.",
   [("Métodos: ISO, red con PXE, desatendida", "Se puede instalar desde una imagen ISO, por la red con PXE, o de forma desatendida."),
    ("Kickstart (RHEL) · preseed (Debian) · autoinstall (Ubuntu)", "Para la desatendida se usan ficheros Kickstart en RHEL, preseed en Debian y autoinstall o cloud-init en Ubuntu."),
    ("Windows: unattend.xml con WDS, MDT, ConfigMgr", "En Windows, ficheros de respuesta unattend punto xml con Windows Deployment Services, MDT o Configuration Manager."),
    ("Nube: golden images, cloud-init, IaC", "En la nube y la virtualización se usan plantillas o golden images, cloud-init e infraestructura como código.")])

sc("2.2 Instalación y arranque", "Arranque: firmware y particiones",
   "El proceso de arranque tiene cuatro pasos. El primero es el firmware, que hace la autocomprobación POST e inicializa el hardware.",
   [("BIOS + MBR: 4 primarias, discos hasta 2 TiB", "La bios es el firmware heredado, con el esquema de particiones MBR: máximo cuatro particiones primarias, o tres primarias y una extendida, y discos de hasta dos tebibytes."),
    ("UEFI + GPT: 128 particiones, discos > 2 TiB", "La u e efe i es el firmware moderno, con particiones GPT: hasta ciento veintiocho particiones por defecto y discos de más de dos tebibytes."),
    ("Partición ESP en FAT32", "Usa una partición del sistema EFI, la ESP, formateada en FAT treinta y dos, con los cargadores de arranque."),
    ("Secure Boot: solo cargadores y núcleos firmados", "Y sobre todo ofrece el arranque seguro, Secure Boot: solo ejecuta cargadores y núcleos firmados con claves de confianza, lo que protege frente a bootkits y rootkits.")])

sc("2.2 Instalación y arranque", "Arranque: cargador, núcleo e init",
   "Después del firmware vienen el cargador, el núcleo y el proceso de inicio.",
   [("2. Cargador: GRUB 2 · bootmgr + BCD (bcdedit)", "Segundo paso, el cargador de arranque. En Linux, GRUB dos, cuya configuración se genera con grub2-mkconfig o update-grub. En Windows, bootmgr, con la configuración en la BCD, que se edita con bcdedit."),
    ("3. Núcleo + initramfs → monta la raíz", "Tercero, el núcleo: detecta el hardware, carga los controladores y el initramfs, y monta el sistema de ficheros raíz."),
    ("4. init = PID 1 → systemd", "Cuarto, el proceso de inicio, el primer proceso del espacio de usuario, con pid uno. En Linux es systemd, que sustituyó al SysV init clásico y a Upstart."),
    ("Windows: smss.exe, wininit, services.exe, winlogon", "En Windows intervienen smss, el gestor de sesiones; wininit; services, el gestor de servicios; y winlogon para el inicio de sesión.")])

sc("2.2 Instalación y arranque", "systemd",
   "systemd lo crearon Lennart Poettering y Kay Sievers en Red Hat en dos mil diez. Gestiona servicios mediante unidades y arranca en paralelo según las dependencias.",
   [("Unidades: .service .socket .target .mount .timer", "Las unidades pueden ser de tipo service, socket, target, mount, timer, path o device."),
    ("multi-user.target = nivel 3 · graphical.target = nivel 5", "Los targets sustituyen a los niveles de ejecución: multi-user target equivale al nivel tres, multiusuario con red y sin gráficos; graphical target al nivel cinco; rescue al uno; poweroff al cero; y reboot al seis."),
    ("systemctl start | stop | enable | status", "La orden principal es systemctl: start, stop, restart y status para el estado; enable y disable para el arranque automático; y set-default para el target por defecto."),
    ("journalctl -u servicio · -f · -b", "Los registros se consultan con journalctl: guion u para un servicio, guion efe para seguir en tiempo real y guion be para el arranque actual.")])

sc("2.3 Usuarios y grupos", "Usuarios en Linux",
   "Cada usuario de Linux tiene un nombre, un identificador numérico o UID, un grupo principal, un directorio personal y un shell.",
   [("root = UID 0 · sistema < 1000 · normales ≥ 1000", "El superusuario root tiene el UID cero y todos los privilegios. Los usuarios del sistema tienen UID menores de mil y los normales, a partir de mil."),
    ("/etc/passwd: legible por todos (la «x»)", "El fichero barra etc barra passwd guarda las cuentas y lo puede leer todo el mundo. La equis indica que la contraseña está en shadow."),
    ("/etc/shadow: hashes (SHA-512, yescrypt), solo root", "Barra etc barra shadow guarda los resúmenes de las contraseñas con sal, por ejemplo con SHA quinientos doce o yescrypt, y la caducidad. Solo lo lee root."),
    ("/etc/group · /etc/login.defs · /etc/skel", "Además: barra etc barra group con los grupos; login punto defs con los valores por defecto; y skel, la plantilla del directorio personal.")])

sc("2.3 Usuarios y grupos", "Órdenes de usuarios, sudo y PAM",
   "Estas son las órdenes que más se preguntan.",
   [("useradd · usermod -aG · userdel -r · passwd · chage", "useradd crea usuarios; usermod los modifica, por ejemplo guion a ge mayúscula para añadir a un grupo; userdel guion erre borra también su directorio; passwd cambia la contraseña; y chage gestiona la caducidad."),
    ("id · who · w · last · su - ", "id muestra UID, grupos; who, w y last muestran sesiones; y su cambia de usuario, con su guion cargando su entorno."),
    ("sudo → /etc/sudoers (visudo) · grupos wheel / sudo", "sudo ejecuta órdenes con privilegios de otro usuario según barra etc barra sudoers, que se edita con visudo. Registra lo ejecutado y evita compartir la contraseña de root. En RHEL el grupo de administración es wheel y en Debian, sudo."),
    ("PAM: pam_pwquality, pam_faillock", "PAM es el marco modular de autenticación, configurado en barra etc barra pam punto de: aplica la complejidad con pam_pwquality y el bloqueo tras intentos fallidos con pam_faillock."),
    ("Centralizado: LDAP, FreeIPA, AD vía SSSD", "Y la autenticación centralizada se integra con LDAP, FreeIPA o Active Directory mediante SSSD, realmd, Samba Winbind y Kerberos.")])

sc("2.3 Usuarios y grupos", "Usuarios en Windows",
   "En Windows hay cuentas locales y de dominio.",
   [("Locales en la SAM · de dominio en AD", "Las cuentas locales se guardan en la base de datos SAM de cada equipo; las de dominio, en Active Directory."),
    ("SYSTEM · LocalService · NetworkService · gMSA", "Cuentas de servicio: SYSTEM, con el máximo privilegio local; LocalService y NetworkService, con privilegios reducidos; y las cuentas de servicio administradas de grupo, ge eme ese a, con contraseña gestionada por AD."),
    ("SID: identificador único de cada cuenta", "Cada cuenta y grupo tiene un SID, identificador de seguridad único, que es lo que usa el sistema en los permisos, no el nombre."),
    ("UAC (desde Vista): token estándar + elevación", "El control de cuentas de usuario, UAC, desde Vista: incluso los administradores trabajan con un token estándar y piden elevación para tareas administrativas."),
    ("LAPS · Windows Hello · tarjeta inteligente/DNIe", "LAPS gestiona automáticamente contraseñas aleatorias para los administradores locales. Y hay autenticación con Windows Hello o con tarjeta inteligente, como el DNI electrónico.")])

sc("2.4 Permisos", "Permisos en Linux",
   "En Linux el control de acceso es discrecional. Cada fichero tiene propietario, grupo y permisos para tres categorías: usuario, grupo y otros.",
   [("r = 4 · w = 2 · x = 1", "Los permisos son lectura, erre, que vale cuatro; escritura, uve doble, que vale dos; y ejecución, equis, que vale uno."),
    ("En un directorio: x = poder atravesarlo", "En un directorio, la lectura permite listar, la escritura crear o borrar ficheros dentro, y la ejecución permite entrar o atravesarlo."),
    ("755 = rwxr-xr-x · 644 = rw-r--r-- · 600", "Ejemplos en octal: setecientos cincuenta y cinco es rwx, r x, r x, típico de directorios y programas; seiscientos cuarenta y cuatro, típico de ficheros; seiscientos, privado, como las claves SSH. Y setecientos setenta y siete es inseguro."),
    ("chmod · chown usuario:grupo · chgrp", "chmod cambia permisos, en octal o en simbólico como u más x; chown cambia propietario y grupo; y chgrp solo el grupo."),
    ("umask 022 → ficheros 644, directorios 755", "umask es la máscara de los ficheros nuevos: con cero veintidós, los ficheros nacen con seiscientos cuarenta y cuatro y los directorios con setecientos cincuenta y cinco. Con cero veintisiete, seiscientos cuarenta y setecientos cincuenta.")])

sc("2.4 Permisos", "Permisos especiales, ACL y MAC",
   "Los permisos especiales son clásicos de examen.",
   [("SUID 4000: se ejecuta como el propietario (passwd)", "SUID, valor cuatro mil: el ejecutable se ejecuta con los privilegios de su propietario. Ejemplo: passwd, de root, que deja a los usuarios cambiar shadow. Conviene auditarlos."),
    ("SGID 2000: en directorios, heredan el grupo", "SGID, valor dos mil: se ejecuta con el grupo propietario y, en un directorio, los ficheros nuevos heredan su grupo."),
    ("Sticky 1000: solo el dueño borra (/tmp 1777)", "Sticky bit, valor mil: en un directorio, solo el propietario de un fichero puede borrarlo. Es el caso de barra tmp, con permisos mil setecientos setenta y siete."),
    ("ACL: setfacl -m u:ana:rw · getfacl · chattr +i", "Las ACL permiten dar permisos a usuarios y grupos adicionales con setfacl y getfacl. Y el atributo inmutable, chattr más i, impide modificar un fichero incluso a root."),
    ("MAC: SELinux (RHEL) · AppArmor (Ubuntu, SUSE)", "El control de acceso obligatorio añade otra capa: SELinux, de la NSA y Red Hat, por defecto en RHEL, con contextos, y modos enforcing, permissive y disabled; y AppArmor, por defecto en Ubuntu y SUSE, basado en perfiles por ruta.")])

sc("2.4 Permisos", "Permisos en Windows",
   "En Windows, los permisos NTFS se asignan en listas de control de acceso, formadas por entradas que permiten o deniegan.",
   [("DACL controla acceso · SACL controla auditoría", "La DACL controla el acceso y la SACL, la auditoría."),
    ("Control total, modificar, lectura y ejecución…", "Permisos estándar: control total, modificar, lectura y ejecución, mostrar contenido de carpeta, lectura y escritura, con herencia."),
    ("Acumulativos · la denegación explícita prevalece", "Los permisos son acumulativos, pero la denegación explícita prevalece sobre la concesión."),
    ("NTFS + recurso compartido → el más restrictivo", "Al acceder por la red, por SMB, se combinan los permisos de recurso compartido y los NTFS, y el efectivo es el más restrictivo de los dos."),
    ("AGDLP · BitLocker · AppLocker / WDAC", "Buenas prácticas: mínimo privilegio, asignar permisos a grupos con la estrategia AGDLP, cuentas separadas para administrar, cifrado con BitLocker y listas blancas con AppLocker o WDAC.")])

sc("2.5 Almacenamiento", "Sistemas de ficheros en Linux",
   "Para particionar se usan fdisk, gdisk o parted en Linux, y diskpart o la Administración de discos en Windows.",
   [("ext4 (2008): journaling, extents, hasta 1 EiB", "ext cuatro, de dos mil ocho: con journaling y extents, el estándar durante años en Debian y Ubuntu."),
    ("XFS: por defecto en RHEL desde la 7 (no se reduce)", "XFS, de SGI: alto rendimiento con ficheros grandes, por defecto en RHEL desde la versión siete. Ojo: no se puede reducir."),
    ("Btrfs: copy-on-write, snapshots (Fedora, openSUSE)", "Btrfs: copia en escritura, instantáneas, subvolúmenes y sumas de comprobación; por defecto en Fedora y openSUSE."),
    ("ZFS · NFS · SMB/Samba · tmpfs · /proc · /sys", "ZFS, de Sun, con integridad de extremo a extremo. Y sistemas de red como NFS y SMB, y especiales como tmpfs, proc y sys."),
    ("Journaling: registra antes de aplicar → recuperación rápida", "El journaling registra las operaciones en un diario antes de aplicarlas, para recuperar la coherencia rápidamente tras un corte sin revisar todo el disco.")])

sc("2.5 Almacenamiento", "Jerarquía de directorios (FHS)",
   "La jerarquía estándar de Linux, el FHS, es pregunta fija.",
   [("/etc configuración · /var datos variables (logs)", "Barra etc, la configuración del sistema. Barra var, los datos variables, como los registros en var log, las colas y los datos de estado."),
    ("/home usuarios · /root superusuario · /tmp", "Barra home, los directorios personales; barra root, el del superusuario; y barra tmp, los temporales."),
    ("/bin /sbin esenciales · /usr programas · /opt terceros", "Barra bin y barra sbin, los ejecutables esenciales; barra usr, programas y bibliotecas; barra opt, software de terceros."),
    ("/dev dispositivos · /proc y /sys virtuales · /boot", "Barra dev, los dispositivos; barra proc y barra sys, sistemas de ficheros virtuales del núcleo; y barra boot, el núcleo y el cargador.")])

sc("2.5 Almacenamiento", "Montaje y LVM",
   "Los sistemas de ficheros se montan en un directorio del árbol único.",
   [("mount / umount · /etc/fstab (por UUID)", "Se montan con mount y umount, y en el arranque con barra etc barra fstab, preferiblemente identificando el dispositivo por su UUID."),
    ("df -h · du -sh · lsblk · blkid · mkfs · fsck", "df guion hache muestra el espacio libre; du el ocupado por directorios; lsblk y blkid los dispositivos; mkfs crea sistemas de ficheros y fsck los repara."),
    ("LVM: PV → VG → LV", "LVM, el gestor de volúmenes lógicos: los volúmenes físicos, pe uve, se agrupan en grupos de volúmenes, uve ge, de los que se crean volúmenes lógicos, ele uve."),
    ("Ventajas: ampliar en caliente, snapshots", "Permite redimensionar en caliente, hacer instantáneas para copias coherentes y abarcar varios discos."),
    ("mdadm (RAID) · LUKS (cifrado) · cuotas", "Además: RAID por software con mdadm, cifrado de discos con LUKS y cuotas por usuario o grupo.")])

sc("2.5 Almacenamiento", "Almacenamiento en Windows",
   "En Windows el sistema de ficheros estándar es NTFS.",
   [("NTFS: journaling, ACL, EFS, cuotas, VSS", "NTFS tiene journaling, permisos y ACL, cifrado EFS, compresión, cuotas e instantáneas con VSS, el servicio de instantáneas de volumen."),
    ("ReFS (Server 2012): integridad y resiliencia", "ReFS, desde Windows Server dos mil doce, está pensado para la integridad y la resiliencia frente a la corrupción."),
    ("Storage Spaces · S2D (hiperconvergencia)", "Espacios de almacenamiento agrupa discos con reflejo o paridad, y Storage Spaces Direct ofrece almacenamiento definido por software para la hiperconvergencia."),
    ("DFS (espacios de nombres, DFS-R) · FSRM", "DFS da espacios de nombres unificados y replicación DFS-R; y FSRM gestiona cuotas, filtrado de ficheros e informes.")])

sc("2.6 Software y parches", "Paquetes en Linux",
   "Un paquete contiene el software compilado, su configuración, documentación y metadatos, incluidas las dependencias.",
   [(".rpm (Red Hat, SUSE) · .deb (Debian, Ubuntu)", "Hay dos formatos: punto rpm, en la familia Red Hat y SUSE; y punto deb, en Debian y Ubuntu."),
    ("Bajo nivel: rpm, dpkg (sin dependencias)", "Los gestores de bajo nivel, rpm y dpkg, instalan paquetes sueltos sin resolver dependencias."),
    ("Alto nivel: dnf (sucesor de yum), apt, zypper, pacman", "Los de alto nivel descargan de repositorios y resuelven dependencias: dnf, sucesor de yum en RHEL y Fedora; apt en Debian y Ubuntu; zypper en SUSE; y pacman en Arch."),
    ("apt update ≠ apt upgrade", "Ojo: apt update actualiza la lista de paquetes, y apt upgrade actualiza los paquetes instalados."),
    ("Repos firmados GPG · EPEL, PPA · Satellite", "Los repositorios van firmados con GPG. Hay repos de terceros como EPEL o los PPA, y réplicas internas con Red Hat Satellite o SUSE Manager. Y formatos universales: Flatpak, Snap y AppImage.")])

sc("2.6 Software y parches", "Software y parches en Windows",
   "En Windows se instala con MSI, MSIX, la Microsoft Store o winget.",
   [("WSUS: aprobar y distribuir actualizaciones", "WSUS es un servidor local que descarga las actualizaciones de Microsoft y permite aprobarlas y distribuirlas de forma controlada. Microsoft anunció en dos mil veinticuatro que deja de desarrollarlo."),
    ("Configuration Manager · Intune · Patch Tuesday", "Configuration Manager gestiona software y despliegues a gran escala; Intune, los dispositivos desde la nube. Y el Patch Tuesday: Microsoft publica sus parches el segundo martes de cada mes."),
    ("Gestión de parches: identificar → … → verificar", "La gestión de parches consiste en identificar, evaluar, probar, aprobar, desplegar y verificar, priorizando por criticidad."),
    ("CVSS · CVE · KEV · CCN-CERT", "La criticidad se mide con CVSS, las vulnerabilidades se identifican con CVE, y hay que vigilar el catálogo KEV y los avisos del CCN-CERT."),
    ("ENS op.exp.4 · nada fuera de soporte (EOL)", "El ENS lo exige en la medida op punto exp punto cuatro, mantenimiento y actualizaciones de seguridad. Y los sistemas fuera de soporte, como CentOS siete o Server dos mil doce, son un riesgo grave.")])

sc("2.7 Procesos y tareas", "Procesos y señales en Linux",
   "Para ver procesos: ps aux, top y htop.",
   [("kill: SIGTERM 15 (por defecto) · SIGKILL 9", "kill envía señales: SIGTERM, la quince, es la terminación ordenada y la señal por defecto; SIGKILL, la nueve, es inmediata y el proceso no puede capturarla."),
    ("SIGHUP 1 (recargar) · SIGINT 2 (Ctrl+C)", "SIGHUP, la uno, se usa para recargar configuración; SIGINT, la dos, es control ce."),
    ("nice / renice: −20 (máx.) a 19 (mín.)", "nice y renice cambian la prioridad: de menos veinte, la máxima, a diecinueve, la mínima."),
    ("bg · fg · & · nohup · lsof · uptime", "bg, fg y ampersand controlan los trabajos; nohup mantiene un proceso al cerrar la sesión; lsof muestra ficheros y puertos abiertos; y uptime la carga media de uno, cinco y quince minutos."),
    ("free · vmstat · iostat · sar · strace", "Y para el rendimiento: free para la memoria, vmstat, iostat y sar; y strace para ver las llamadas al sistema de un proceso.")])

sc("2.7 Procesos y tareas", "Tareas programadas: cron",
   "Los demonios son procesos en segundo plano, normalmente acabados en de, como sshd o crond, adoptados por systemd. cron ejecuta tareas periódicas.",
   [("min · hora · día mes · mes · día semana (0 y 7 = dom.)", "Cada línea de crontab tiene cinco campos: minuto, hora, día del mes, mes y día de la semana, donde cero y siete son domingo. Después, la orden."),
    ("30 2 * * 1-5  → 2:30 de lunes a viernes", "Por ejemplo, treinta, dos, asterisco, asterisco, uno guion cinco: a las dos y media de lunes a viernes."),
    ("10 4 1 * *  → 4:10 del día 1 de cada mes", "Diez, cuatro, uno, asterisco, asterisco: a las cuatro y diez del día uno de cada mes."),
    ("0 */4 * * 3,7  → cada 4 h, miércoles y domingos", "Y cero, asterisco barra cuatro, asterisco, asterisco, tres coma siete: cada cuatro horas los miércoles y los domingos."),
    ("crontab -e · at (una vez) · anacron · .timer", "Se edita con crontab guion e. at programa una ejecución única; anacron ejecuta las tareas aunque el equipo estuviera apagado; y systemd ofrece los temporizadores punto timer.")])

sc("2.7 Procesos y tareas", "Registros en Linux",
   "Los registros se consultan con journalctl, del diario de systemd, y con rsyslog, que escribe en barra var barra log.",
   [("messages / syslog · secure / auth.log", "Mensajes generales en messages, en RHEL, o syslog, en Debian. Autenticación en secure, en RHEL, o auth punto log, en Debian. Y dmesg para el núcleo."),
    ("Severidad (RFC 5424): 0 emerg … 7 debug", "Los niveles de gravedad de syslog, del RFC cinco mil cuatrocientos veinticuatro, van de cero, emergencia, a siete, depuración: emerg, alert, crit, err, warning, notice, info y debug."),
    ("logrotate · envío a un SIEM · auditd", "logrotate rota los registros para que no crezcan sin límite. Se centralizan en un servidor o en un SIEM, como Wazuh o Splunk. Y auditd audita accesos y llamadas al sistema.")])

sc("2.7 Procesos y tareas", "Procesos, servicios y eventos en Windows",
   "En Windows tenemos el Administrador de tareas, el Monitor de recursos y el Monitor de rendimiento, perfmon, con sus contadores. Y las herramientas Sysinternals.",
   [("services.msc · sc · Get-Service · tipos de inicio", "Servicios: consola services punto msc, la orden sc y cmdlets como Get-Service. Tipos de inicio: automático, automático retrasado, manual y deshabilitado."),
    ("Programador de tareas · schtasks", "El Programador de tareas, con la orden schtasks, usa desencadenadores y acciones."),
    ("Visor de eventos: 4624 correcto · 4625 fallido", "En el Visor de eventos, el registro de Seguridad guarda la auditoría: el evento cuatro mil seiscientos veinticuatro es un inicio de sesión correcto; el cuatro mil seiscientos veinticinco, uno fallido; el cuatro mil setecientos veinte, la creación de una cuenta; y el cuatro mil setecientos cuarenta, una cuenta bloqueada."),
    ("Registro: HKLM (equipo) · HKCU (usuario)", "El Registro de Windows es una base de datos jerárquica de configuración. Sus claves raíz principales son HKLM, la configuración del equipo, y HKCU, la del usuario actual, además de HKU, HKCR y HKCC. Se edita con regedit o reg.")])

sc("2.8 Automatización", "Shell y scripts",
   "La automatización empieza por el shell bash.",
   [("grep · sed · awk · find · tar -czvf", "Órdenes clave: grep busca patrones con expresiones regulares; sed edita flujos; awk procesa por campos; find busca ficheros; y tar guion c z v f empaqueta y comprime."),
    ("> sobrescribe · >> añade · 2> errores · |", "Redirecciones: mayor que sobrescribe la salida; dos mayores, añade; dos mayor que, redirige los errores. Y la tubería pasa la salida de una orden a la siguiente."),
    ("ln -s destino enlace (sin -s: enlace duro)", "ln guion ese crea un enlace simbólico, por ejemplo ln guion ese test soft_link. Sin guion ese, se crea un enlace duro, otro nombre para el mismo i-nodo."),
    ("SSH con claves: PermitRootLogin no", "Acceso remoto con SSH, mejor con claves públicas, con ssh-keygen y ssh-copy-id, deshabilitando el acceso directo de root y la autenticación por contraseña. Y para copiar, scp, sftp y rsync."),
    ("#!/bin/bash · $1 $@ $# · $? = 0 éxito", "Los scripts empiezan por el shebang, almohadilla exclamación barra bin barra bash; usan parámetros como dólar uno; y el código de salida dólar interrogación vale cero si todo fue bien.")])

sc("2.8 Automatización", "PowerShell",
   "PowerShell, de Microsoft, de dos mil seis, es shell y lenguaje de scripting.",
   [("Orientado a objetos: la tubería pasa objetos .NET", "Su gran diferencia: es orientado a objetos. La tubería transmite objetos de punto net, no texto."),
    ("5.1 (Windows) · 7 (libre, multiplataforma)", "Windows PowerShell cinco punto uno viene en Windows; PowerShell siete es de código abierto y multiplataforma."),
    ("Cmdlets Verbo-Sustantivo: Get-Process", "Los cmdlets siguen la forma verbo guion sustantivo: Get-Process, Get-Service, New-ADUser, Where-Object o Get-Help."),
    ("Remoting: Invoke-Command, Enter-PSSession", "Administración remota con PowerShell Remoting, por WinRM o SSH, con Invoke-Command y Enter-PSSession."),
    ("Execution policy: RemoteSigned · DSC · JEA", "Las directivas de ejecución, como Restricted, AllSigned o RemoteSigned, controlan qué scripts se ejecutan. DSC es la configuración declarativa y JEA, la administración delegada con mínimos privilegios.")])

sc("2.9 Directorio", "Servicios de directorio y LDAP",
   "Un servicio de directorio es una base de datos jerárquica y distribuida, optimizada para lectura, con la información de usuarios, grupos, equipos y recursos, que centraliza la identificación, la autenticación y la autorización.",
   [("LDAPv3 (RFC 4511) · puerto 389 · LDAPS 636", "LDAP es el protocolo ligero de acceso a directorios, versión tres, RFC cuatro mil quinientos once. Usa el puerto trescientos ochenta y nueve, y seiscientos treinta y seis para LDAPS."),
    ("Deriva de X.500 (simplifica DAP)", "Deriva del estándar X quinientos de la UIT, del que simplifica el protocolo DAP."),
    ("DN: cn=Ana López,ou=Informática,dc=ministerio,dc=es", "Las entradas forman un árbol, el DIT, y cada una se identifica por su nombre distinguido, el DN, por ejemplo: ce ene igual Ana López, o u igual Informática, de ce igual ministerio, de ce igual es."),
    ("Operaciones: bind, search, add, modify… · LDIF", "Operaciones: bind para autenticarse, search con filtros, compare, add, delete y modify. El formato de intercambio es LDIF."),
    ("OpenLDAP, 389 DS, FreeIPA, ApacheDS, OpenDJ, AD", "Productos: OpenLDAP, 389 Directory Server, FreeIPA, Apache Directory Server, OpenDS continuado como OpenDJ, eDirectory y Active Directory. Ojo: el Finder de Apple no es un directorio, es el gestor de ficheros de macOS.")])

sc("2.9 Directorio", "Active Directory: estructura",
   "Active Directory, de Microsoft, apareció con Windows dos mil Server. Su componente principal es AD DS.",
   [("Dominio: unidad administrativa y de seguridad", "El dominio es la unidad administrativa y de seguridad básica, identificada por un nombre DNS."),
    ("Árbol: espacio de nombres DNS contiguo", "El árbol es un conjunto de dominios con espacio de nombres contiguo, unidos por confianzas transitivas y bidireccionales."),
    ("Bosque: comparte esquema y catálogo global → límite de seguridad", "El bosque agrupa uno o varios árboles que comparten esquema, configuración y catálogo global. Es el límite de seguridad de AD."),
    ("OU: organizar, delegar y aplicar GPO", "Las unidades organizativas son contenedores dentro del dominio para organizar objetos, delegar la administración y aplicar directivas."),
    ("DC (NTDS.dit, multimaestro) · RODC · sitios · GC", "Estructura física: los controladores de dominio guardan la base de datos en el fichero NTDS punto dit, con replicación multimaestro; los RODC son de solo lectura; los sitios agrupan subredes bien conectadas; y el catálogo global tiene una copia parcial de todo el bosque.")])

sc("2.9 Directorio", "Los cinco roles FSMO",
   "Hay cinco funciones que solo puede realizar un único controlador de dominio: los roles FSMO, o maestros de operaciones.",
   [("Bosque: maestro de esquema", "A nivel de bosque, el maestro de esquema, que realiza las modificaciones del esquema."),
    ("Bosque: maestro de nomenclatura de dominios", "Y el maestro de nomenclatura de dominios, que añade o quita dominios del bosque."),
    ("Dominio: maestro RID", "A nivel de dominio, el maestro RID, que asigna bloques de identificadores relativos para formar los SID."),
    ("Dominio: emulador de PDC (hora, contraseñas, bloqueos)", "El emulador de PDC, que es la referencia horaria del dominio y gestiona cambios de contraseña y bloqueos de cuentas."),
    ("Dominio: maestro de infraestructura", "Y el maestro de infraestructura, que actualiza las referencias a objetos de otros dominios. Dos de bosque y tres de dominio.")])

sc("2.9 Directorio", "Kerberos, DNS y GPO",
   "La autenticación por defecto en Active Directory es Kerberos versión cinco.",
   [("Kerberos: KDC = AS (TGT) + TGS · puerto 88", "Kerberos usa tickets y criptografía simétrica con un tercero de confianza, el KDC, que tiene el servicio de autenticación, que emite el TGT, y el servicio de concesión de tickets, TGS. Usa el puerto ochenta y ocho."),
    ("Desfase horario máximo: 5 minutos · NTLM heredado", "Exige sincronización horaria, con un desfase máximo de cinco minutos por defecto. NTLM es el protocolo heredado, menos seguro, que conviene restringir."),
    ("AD depende del DNS (registros SRV)", "AD depende del DNS para localizar los controladores, mediante registros SRV."),
    ("GPO: orden LSDOU (Local, Sitio, Dominio, OU)", "Las directivas de grupo, GPO, se aplican en el orden LSDOU: local, sitio, dominio y unidad organizativa. La última prevalece, salvo que se bloquee la herencia o se marque como exigida."),
    ("gpmc.msc · gpupdate /force · gpresult", "Se gestionan con gpmc punto msc; gpupdate barra force fuerza su actualización; y gpresult muestra las aplicadas. Las plantillas del CCN para el ENS se aplican con GPO.")])

sc("2.9 Directorio", "Grupos, nube y seguridad de AD",
   "Los grupos de AD pueden ser de seguridad o de distribución.",
   [("Ámbito: dominio local · global · universal", "Por ámbito, de dominio local, para dar permisos sobre recursos; globales, para agrupar usuarios del mismo dominio; y universales, para todo el bosque."),
    ("AD CS · AD FS · AD LDS · Samba 4 como DC", "Otros servicios: AD CS, autoridad de certificación; AD FS, federación con SAML; y AD LDS, directorio para aplicaciones. Y Samba cuatro puede actuar como controlador de dominio compatible con AD."),
    ("Entra ID (antes Azure AD) + Entra Connect", "En la nube, Microsoft Entra ID, antes Azure AD, con acceso condicional y doble factor, sincronizado con el AD local mediante Entra Connect."),
    ("Ataques: pass-the-hash, Kerberoasting, Golden Ticket", "AD es objetivo prioritario: pass-the-hash, pass-the-ticket, Kerberoasting o el Golden Ticket, que falsifica TGT con el hash de la cuenta krbtgt."),
    ("Defensa: modelo de niveles 0-1-2, PAW, LAPS", "Defensas: el modelo de niveles, con el nivel cero para controladores y la identidad, uno para servidores y dos para puestos; estaciones de acceso privilegiado; LAPS; y herramientas como PingCastle o BloodHound.")])

sc("2.10 Supervisión", "Monitorización y rendimiento",
   "La monitorización supervisa el estado, el rendimiento, los registros y los eventos, con umbrales y alertas. El ENS la exige en el grupo op punto mon.",
   [("Nagios/Icinga · Zabbix · Prometheus + Grafana", "Herramientas: Nagios e Icinga, Zabbix, Prometheus con Grafana, Checkmk o SCOM."),
    ("Carga media (1, 5, 15 min) vs. nº de núcleos", "La carga media se mide en uno, cinco y quince minutos, y se compara con el número de núcleos."),
    ("CPU: iowait, steal · memoria: OOM killer", "En la CPU importan el iowait, espera de entrada y salida, y el steal en las máquinas virtuales. En memoria, el OOM killer de Linux mata procesos cuando se agota."),
    ("sysctl · ulimit · tuned · cgroups", "Ajuste: parámetros del núcleo con sysctl, límites por usuario con ulimit, perfiles tuned en RHEL y los cgroups, base de los contenedores."),
    ("HA: Pacemaker + Corosync · WSFC", "Alta disponibilidad con clústeres: Pacemaker y Corosync en Linux, y los clústeres de conmutación por error de Windows Server.")])

sc("2.11 Bastionado", "Bastionado (hardening)",
   "Bastionar es reducir la superficie de ataque y aplicar una configuración segura.",
   [("Instalación mínima · Server Core · fuera servicios", "Instalación mínima, Server Core cuando sea posible, y deshabilitar servicios, puertos y cuentas innecesarios."),
    ("Mínimo privilegio · MFA · parches", "Contraseñas robustas, doble factor para administrar, mínimo privilegio con sudo y UAC, y sistema actualizado."),
    ("firewalld · nftables (sucesor de iptables) · ufw", "Cortafuegos local: firewalld, nftables, sucesor de iptables, o ufw en Ubuntu; y el Firewall de Windows Defender."),
    ("Secure Boot · LUKS / BitLocker · EDR (microCLAUDIA)", "Proteger el arranque con Secure Boot, cifrar con LUKS o BitLocker, y usar EDR. En el sector público, el CCN ofrece microCLAUDIA frente al ransomware."),
    ("Fuera Telnet, FTP, SMBv1, NTLMv1, TLS 1.0/1.1", "Y desactivar protocolos inseguros: Telnet, FTP sin cifrar, SMB versión uno, NTLM versión uno y TLS uno punto cero y uno punto uno.")])

sc("2.11 Bastionado", "Guías y medidas del ENS",
   "Para bastionar hay guías de referencia.",
   [("CCN-STIC serie 500 (Windows) · 600 (otros)", "Las guías CCN-STIC: la serie quinientos para entornos Windows y la seiscientos para otros, como Linux, servidores web o bases de datos."),
    ("CIS Benchmarks · DISA STIG · baselines de Microsoft", "También los CIS Benchmarks, los perfiles DISA STIG y las líneas base de seguridad de Microsoft."),
    ("Comprobación: OpenSCAP · Lynis · CLARA (CCN)", "Para comprobar el cumplimiento: OpenSCAP, Lynis para Unix y Linux, y CLARA, del CCN, para el ENS en Windows."),
    ("ENS: op.exp.2 configuración · op.exp.4 parches", "En el ENS: op exp dos, configuración de seguridad; op exp tres, gestión de la configuración; op exp cuatro, actualizaciones; op exp seis, código dañino; op exp ocho, registro de actividad; op acc, control de acceso; y eme pe e cu, protección de los equipos.")])

sc("3.1 Software de base", "Servidores web y de aplicaciones",
   "Pasamos al resto del software de base, que administran los equipos de sistemas y explotación.",
   [("Apache httpd (MPM prefork/worker/event, .htaccess)", "Apache HTTP Server: modular, con virtual hosts, módulos como mod_ssl o mod_rewrite, ficheros punto htaccess y modelos de procesamiento prefork, worker y event."),
    ("Nginx (2004): asíncrono, proxy inverso", "Nginx, de Igor Sysoev, de dos mil cuatro: asíncrono y dirigido por eventos, muy usado como proxy inverso y balanceador."),
    ("IIS: application pools · Caddy: HTTPS automático", "IIS, el servidor web de Windows, aísla las aplicaciones con grupos de aplicaciones. Y Caddy ofrece HTTPS automático."),
    ("TLS 1.2/1.3, HSTS, ACME (Let's Encrypt)", "Configuración segura: TLS uno punto dos y uno punto tres, HSTS y renovación automática de certificados con ACME, como Let's Encrypt."),
    ("Tomcat · WildFly/JBoss · WebLogic · WebSphere", "Servidores de aplicaciones Java: Tomcat, WildFly o JBoss, WebLogic, WebSphere y GlassFish. Se administran fuentes de datos, la memoria de la JVM con equis eme ese y equis eme equis, y los clústeres.")])

sc("3.1 Software de base", "Middleware y otros servicios",
   "El software de base incluye mucho más.",
   [("Colas: IBM MQ, RabbitMQ, Kafka · ESB · CICS, Tuxedo", "Middleware de mensajería: IBM MQ, RabbitMQ, ActiveMQ o Kafka; buses de servicios; y monitores de transacciones como CICS y Tuxedo."),
    ("DNS (BIND) · DHCP · NTP (chrony) · proxy (Squid)", "Servicios de red: DNS con BIND, DHCP, NTP con chrony y proxy con Squid."),
    ("Hora oficial: Real Instituto y Observatorio de la Armada", "Dato de examen: la hora oficial en España la da el Real Instituto y Observatorio de la Armada."),
    ("Hipervisores: ESXi, Hyper-V, KVM, Proxmox", "Virtualización: VMware ESXi, Hyper-V, KVM y Proxmox; y contenedores con Docker, Podman, Kubernetes y OpenShift."),
    ("Backup: Veeam, Commvault, NetBackup, Bacula", "Y software de copias como Veeam, Commvault, NetBackup o Bacula.")])

sc("3.2 Ciclo de vida", "Ciclo de vida y licencias",
   "Por último, el ciclo de vida y las licencias.",
   [("Planificar → adquirir → instalar → operar → migrar → retirar", "El ciclo de vida del software de base: planificación, adquisición, instalación, operación y mantenimiento, migración y retirada."),
    ("Microsoft Fixed Lifecycle: 5 + 5 años · RHEL 10", "Las políticas de soporte marcan el ritmo: la Fixed Lifecycle de Microsoft da cinco años de soporte estándar y cinco de ampliado en servidores; RHEL, diez; y Ubuntu, sus LTS."),
    ("SAM · ISO/IEC 19770 · CMDB", "La gestión de activos de software, SAM, inventaría instalaciones y licencias, por usuario, dispositivo, núcleo o suscripción, según la norma ISO IEC diecinueve mil setecientos setenta."),
    ("Ley 40/2015 arts. 157-158 · CTT · EUPL", "El software libre en la Administración lo promueven la Ley cuarenta de dos mil quince, artículos ciento cincuenta y siete y ciento cincuenta y ocho, y el ENI, con el Centro de Transferencia de Tecnología y la licencia EUPL."),
    ("Acuerdos marco de la DG de Racionalización", "Y la contratación se canaliza con los acuerdos marco de la Dirección General de Racionalización y Centralización de la Contratación.")])

sc("Repaso final", "Lo que no puede fallarte en el examen",
   "Terminamos con un repaso rápido de lo imprescindible.",
   [("Núcleos: monolítico, micronúcleo, híbrido", "Arquitecturas del núcleo: Linux monolítico modular, Mach y QNX micronúcleo, Windows y macOS híbridos."),
    ("Arranque: UEFI/GPT → GRUB 2 → núcleo → systemd", "El arranque: firmware, GRUB dos, núcleo con initramfs y systemd como pid uno."),
    ("rwx = 4-2-1 · SUID 4000 · SGID 2000 · sticky 1000", "Los permisos: cuatro, dos, uno; y los especiales, cuatro mil, dos mil y mil."),
    ("cron: min hora día mes díasemana", "cron: minuto, hora, día del mes, mes y día de la semana."),
    ("AD: bosque = límite de seguridad · 5 FSMO · LSDOU", "Y Active Directory: el bosque como límite de seguridad, los cinco roles FSMO, Kerberos en el puerto ochenta y ocho y las GPO en orden LSDOU. Mucho ánimo con el estudio.")])
