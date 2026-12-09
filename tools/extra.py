# Escenas de ampliación: (insertar_tras_titulo, sec, title, intro, items)
X = []
def ex(after, sec, title, intro, items): X.append((after, dict(sec=sec, title=title, intro=intro, items=items)))

ex("Microsoft Windows", "1.5 Principales SO", "Evolución de Windows y otros sistemas",
   "Repasemos la evolución de Windows y otros sistemas que también se preguntan.",
   [("MS-DOS (1981) · Windows 1.0 (1985) · 3.x · 9x", "MS-DOS es de mil novecientos ochenta y uno y Windows uno punto cero de mil novecientos ochenta y cinco. Después vinieron Windows tres equis y la línea nueve equis: noventa y cinco, noventa y ocho y Millennium."),
    ("Línea NT: 2000, XP (2001), Vista, 7, 8, 10 (2015), 11", "De la línea ene te salen Windows dos mil, XP en dos mil uno, Vista, siete, ocho, diez en dos mil quince y once, con actualizaciones anuales de funciones como la veinticuatro hache dos y la veinticinco hache dos."),
    ("Server: con escritorio, Server Core, Nano Server", "Windows Server se instala con experiencia de escritorio, como Server Core, administrado en remoto o con PowerShell, o como Nano Server, para contenedores. Hay también una edición Essentials."),
    ("Mainframe: z/OS (sucesor de MVS), IBM i (OS/400), OpenVMS", "En grandes sistemas: IBM zeta O ese, sucesor de MVS; IBM i, antes OS cuatrocientos, para los IBM Power; y OpenVMS. También zeta VM y Linux en IBM Zeta."),
    ("Móviles: Android (núcleo Linux) · iOS (derivado de macOS)", "Y en móviles, Android, de Google, basado en el núcleo Linux, e iOS e iPadOS, de Apple, derivados de macOS.")])

ex("systemd", "2.2 Instalación y arranque", "systemd: más órdenes",
   "Algunas órdenes más de systemd que conviene conocer.",
   [("is-active · list-units · daemon-reload · get-default", "systemctl is-active comprueba si un servicio está activo; list-units lista las unidades; daemon-reload recarga los ficheros de unidad tras modificarlos; y get-default muestra el target por defecto."),
    ("hostnamectl · timedatectl · localectl · loginctl", "hostnamectl gestiona el nombre del equipo; timedatectl, la fecha, la zona horaria y la sincronización; localectl, el idioma y el teclado; y loginctl, las sesiones."),
    ("systemd-analyze: tiempo de arranque", "systemd-analyze analiza cuánto tarda el arranque y qué unidades lo retrasan."),
    ("Antes: SysV init, runlevels 0-6, /etc/init.d", "Antes de systemd, el SysV init usaba niveles de ejecución del cero al seis y scripts en barra etc barra init punto de. El cero es apagar, el uno monousuario, el tres multiusuario sin gráficos, el cinco gráfico y el seis reiniciar.")])

ex("Órdenes de usuarios, sudo y PAM", "2.3 Usuarios y grupos", "Grupos y bloqueo de cuentas en Linux",
   "Completamos la gestión de usuarios con los grupos y el bloqueo de cuentas.",
   [("groupadd · groupmod · groupdel · gpasswd", "Los grupos se crean con groupadd, se modifican con groupmod, se borran con groupdel, y gpasswd administra sus miembros y su contraseña."),
    ("/etc/gshadow · adduser (Debian, interactivo)", "Las contraseñas de grupo van en barra etc barra gshadow. En Debian existe adduser, más interactivo que useradd."),
    ("Bloquear: usermod -L · passwd -l", "Para bloquear una cuenta se usa usermod guion ele mayúscula o passwd guion ele minúscula."),
    ("chage: días mínimos, máximos, aviso, inactividad", "chage define la caducidad de la contraseña: días mínimos y máximos entre cambios, días de aviso e inactividad tras caducar."),
    ("NSS: /etc/nsswitch.conf", "Y NSS, el Name Service Switch, configurado en barra etc barra nsswitch punto conf, indica de dónde se obtienen usuarios, grupos o nombres de equipo: ficheros locales, LDAP o el sistema SSSD.")])

ex("Usuarios en Windows", "2.3 Usuarios y grupos", "Grupos y políticas de contraseñas en Windows",
   "Sigamos con los grupos y las políticas de contraseñas de Windows.",
   [("Administrador (deshabilitar o renombrar) · Invitado", "La cuenta integrada Administrador está deshabilitada por defecto en los clientes, o conviene renombrarla o deshabilitarla. La cuenta Invitado viene deshabilitada."),
    ("Grupos: Administradores, Usuarios, Escritorio remoto…", "Grupos locales integrados: Administradores, Usuarios, Usuarios de escritorio remoto, Operadores de copia de seguridad, Usuarios del registro de rendimiento y el heredado Usuarios avanzados."),
    ("lusrmgr.msc · net user · New-LocalUser", "Las cuentas locales se gestionan con lusrmgr punto msc, la orden net user o cmdlets como New-LocalUser y Add-LocalGroupMember."),
    ("secpol.msc: longitud, complejidad, historial, vigencia, bloqueo", "En la directiva de seguridad local, secpol punto msc, o en las GPO del dominio, se fijan la longitud mínima, la complejidad, el historial, la vigencia máxima y mínima y el umbral de bloqueo tras intentos fallidos."),
    ("runas · Ejecutar como administrador", "Y para elevar puntualmente se usa Ejecutar como administrador o la orden runas.")])

ex("Permisos en Linux", "2.4 Permisos", "Leer la salida de ls -l",
   "La salida de ls guion ele es una pregunta clásica.",
   [("-rwxr-x--- → tipo + propietario + grupo + otros", "Por ejemplo, guion, r w x, r guion x, guion guion guion. El primer carácter es el tipo de fichero, y luego van tres permisos para el propietario, tres para el grupo y tres para los demás."),
    ("Tipo: -  d  l  c  b  p  s", "Tipos: guion es un fichero normal; de, un directorio; ele, un enlace simbólico; ce y be, dispositivos de caracteres y de bloques; pe, una tubería; y ese, un socket."),
    ("chmod simbólico: u+x · g-w · o=r · a+r · -R", "chmod en modo simbólico: u más equis añade ejecución al propietario; ge menos uve doble quita escritura al grupo; o igual erre deja solo lectura a los demás; a más erre añade lectura a todos; y guion erre mayúscula lo aplica de forma recursiva."),
    ("chmod 640 = rw-r----- ", "En octal, chmod seiscientos cuarenta deja lectura y escritura al propietario, solo lectura al grupo y nada a los demás.")])

ex("Permisos especiales, ACL y MAC", "2.4 Permisos", "SELinux y AppArmor a fondo",
   "Profundicemos en el control de acceso obligatorio.",
   [("Contexto SELinux: usuario:rol:tipo:nivel", "SELinux etiqueta procesos y ficheros con un contexto de seguridad: usuario, rol, tipo y nivel. La política se basa sobre todo en el control por tipos, type enforcement."),
    ("getenforce · setenforce · sestatus", "getenforce muestra el modo, setenforce lo cambia en caliente entre enforcing y permissive, y sestatus da el estado completo."),
    ("ls -Z · ps -Z · chcon · restorecon", "ls guion zeta y ps guion zeta muestran los contextos; chcon los cambia y restorecon restaura los contextos por defecto."),
    ("semanage · audit2allow · setsebool", "semanage gestiona la política, audit2allow genera reglas a partir de las denegaciones registradas, y setsebool activa los booleanos de SELinux."),
    ("AppArmor: perfiles por ruta · enforce / complain", "AppArmor usa perfiles por ruta de los programas, más sencillos, con dos modos: enforce, que aplica, y complain, que solo registra.")])

ex("Permisos en Windows", "2.4 Permisos", "Más control de acceso en Windows",
   "Completamos el control de acceso en Windows.",
   [("Propietario: puede cambiar permisos · tomar posesión", "El propietario de un objeto puede cambiar sus permisos, y un administrador puede tomar posesión."),
    ("icacls · Get-Acl · Set-Acl", "Se gestionan desde la pestaña Seguridad, con icacls, o con los cmdlets Get-Acl y Set-Acl. La herencia puede deshabilitarse."),
    ("Compartido: control total, cambiar, leer · ABE", "Los permisos de recurso compartido son control total, cambiar y leer. La buena práctica es dar permisos amplios en el recurso y restringir con NTFS. La enumeración basada en el acceso oculta las carpetas a las que no se tiene acceso."),
    ("Derechos de usuario: iniciar sesión, copias, apagar…", "Los derechos de usuario son privilegios del sistema: iniciar sesión localmente o por Escritorio remoto, hacer copias de seguridad, apagar el sistema o depurar programas."),
    ("DAC dinámico (claims) · EFS · BitLocker con TPM", "Windows Server ofrece el control de acceso dinámico, basado en notificaciones o claims. EFS cifra ficheros y BitLocker cifra volúmenes completos con el TPM.")])

ex("Sistemas de ficheros en Linux", "2.5 Almacenamiento", "Más sistemas de ficheros y directorios",
   "Algunos detalles más del almacenamiento en Linux.",
   [("swap: partición o fichero", "El área de intercambio, swap, puede ser una partición o un fichero."),
    ("FAT32 / exFAT (extraíbles) · NTFS con ntfs-3g o ntfs3", "FAT treinta y dos y exFAT se usan en soportes extraíbles. Linux lee y escribe NTFS con ntfs-3g o con el controlador ntfs tres del núcleo."),
    ("ZFS: RAID-Z, compresión, deduplicación", "ZFS combina sistema de ficheros y gestor de volúmenes, con RAID-Z, compresión y deduplicación."),
    ("/run · /srv · /media · /mnt · /lib", "Más directorios: barra run, datos de ejecución desde el arranque; barra srv, datos de servicios; barra media y barra mnt, puntos de montaje de extraíbles y temporales; y barra lib, bibliotecas y módulos del núcleo."),
    ("usrmerge: /bin y /sbin enlazados a /usr", "En las distribuciones modernas, barra bin y barra sbin son enlaces a barra usr barra bin y barra usr barra sbin; es lo que se llama usrmerge.")])

ex("Montaje y LVM", "2.5 Almacenamiento", "fstab y órdenes de LVM",
   "Veamos fstab y LVM con más detalle.",
   [("fstab: dispositivo · punto · tipo · opciones · dump · fsck", "Cada línea de fstab tiene: dispositivo, punto de montaje, tipo, opciones, dump y el orden de comprobación con fsck."),
    ("Opciones: defaults, noexec, nosuid, nodev, ro", "Opciones de seguridad habituales: noexec impide ejecutar, nosuid ignora los bits SUID, nodev ignora dispositivos y ro monta en solo lectura."),
    ("pvcreate · vgcreate · vgextend · lvcreate · lvextend", "Órdenes de LVM: pvcreate crea volúmenes físicos; vgcreate y vgextend, grupos; y lvcreate y lvextend, volúmenes lógicos."),
    ("Ampliar el FS: xfs_growfs · resize2fs", "Tras ampliar el volumen, se amplía el sistema de ficheros con xfs_growfs en XFS o resize2fs en ext cuatro."),
    ("Stratis · quota / xfs_quota · cryptsetup (dm-crypt)", "Además, Stratis en RHEL, cuotas con quota o xfs_quota, y cifrado LUKS con cryptsetup sobre dm-crypt. Y systemd ofrece unidades punto mount y automontaje.")])

ex("Almacenamiento en Windows", "2.5 Almacenamiento", "Discos y servicios de almacenamiento en Windows",
   "Terminamos el almacenamiento con los discos de Windows.",
   [("Discos básicos (particiones) y dinámicos (en desuso)", "Windows distingue discos básicos, con particiones, y dinámicos, hoy en desuso."),
    ("Volúmenes dinámicos: simple, distribuido, seccionado, reflejado, RAID-5", "Los volúmenes dinámicos pueden ser simples, distribuidos, seccionados, reflejados y RAID cinco."),
    ("diskpart · diskmgmt.msc · cmdlets de Storage", "Se gestionan con diskpart, la Administración de discos, diskmgmt punto msc, o los cmdlets de almacenamiento."),
    ("Desduplicación · Replicación de almacenamiento", "Windows Server ofrece también desduplicación de datos y la Replicación de almacenamiento entre servidores o sitios.")])

ex("Paquetes en Linux", "2.6 Software y parches", "Órdenes de paquetes",
   "Las órdenes de paquetes que más aparecen en el examen.",
   [("rpm -ivh · -qa · -qi · -e", "rpm guion i v hache instala; guion q a lista todos los instalados; guion q i muestra información; y guion e elimina."),
    ("dpkg -i · -l · -r", "dpkg guion i instala un punto deb; guion ele lista; y guion erre elimina."),
    ("dnf install · remove · search · history (deshacer)", "dnf install, remove, update, search, info y list installed. Y dnf history permite ver y deshacer transacciones. También gestiona módulos y flujos de aplicaciones."),
    ("apt full-upgrade · purge · autoremove · show", "apt full-upgrade actualiza resolviendo cambios de dependencias; purge elimina también la configuración; autoremove quita dependencias huérfanas; y show muestra detalles."),
    ("/etc/yum.repos.d · /etc/apt/sources.list · ./configure && make", "Los repositorios se configuran en barra etc barra yum punto repos punto de, o en sources punto list en Debian. RHEL se registra con subscription-manager. Y desde el código fuente: configure, make y make install.")])

ex("Software y parches en Windows", "2.6 Software y parches", "Instalación y despliegue en Windows",
   "Más sobre la instalación de software en Windows.",
   [("MSI · .exe · MSIX/AppX · Store · winget · Chocolatey", "Formatos: instaladores MSI y punto exe, paquetes MSIX y AppX, la Microsoft Store, el gestor winget y gestores de terceros como Chocolatey."),
    ("Roles: Administrador del servidor · Windows Admin Center", "Los roles y características se instalan con el Administrador del servidor, Windows Admin Center o el cmdlet Install-WindowsFeature."),
    ("Windows Update for Business · Azure Update Manager", "Otras opciones de actualización: Windows Update for Business y Azure Update Manager."),
    ("Preproducción · ventanas de mantenimiento · marcha atrás", "Buenas prácticas: probar en preproducción, desplegar en ventanas de mantenimiento, tener un plan de marcha atrás y pasar por la gestión de cambios.")])

ex("Procesos y señales en Linux", "2.7 Procesos y tareas", "Más órdenes de procesos",
   "Unas cuantas órdenes más sobre procesos.",
   [("ps aux · ps -ef · pgrep · pstree", "ps aux y ps guion e efe listan todos los procesos; pgrep busca por nombre; y pstree muestra el árbol de procesos."),
    ("killall · pkill (por nombre)", "killall y pkill envían señales a procesos por su nombre en lugar de por su pid."),
    ("SIGSTOP / SIGCONT · jobs", "SIGSTOP detiene un proceso y SIGCONT lo reanuda. jobs lista los trabajos de la sesión."),
    ("mpstat · paquete sysstat (sar)", "mpstat da estadísticas por procesador, y sar, del paquete sysstat, guarda el histórico del rendimiento.")])

ex("Registros en Linux", "2.7 Procesos y tareas", "Facilidades y ficheros de registro",
   "Más detalles de los registros en Linux.",
   [("Facilidades: kern, user, mail, daemon, auth, authpriv, cron, local0-7", "syslog clasifica los mensajes por facilidades: kern, user, mail, daemon, auth, authpriv, cron y local cero a local siete."),
    ("/var/log/cron · boot.log · httpd / nginx", "Otros ficheros: barra var barra log barra cron, boot punto log y los registros de aplicaciones como httpd, apache2 o nginx."),
    ("wtmp · btmp (fallidos) · lastlog", "wtmp registra los inicios de sesión, btmp los fallidos, y lastlog el último acceso de cada usuario."),
    ("rsyslog / syslog-ng por red · Graylog · Elastic", "Se envían por la red con rsyslog o syslog-ng a plataformas como Elastic, Graylog, Splunk o Wazuh."),
    ("auditd: ausearch · aureport", "Y auditd se consulta con ausearch y aureport.")])

ex("Procesos, servicios y eventos en Windows", "2.7 Procesos y tareas", "Herramientas de Windows en detalle",
   "Más herramientas de administración de Windows.",
   [("taskmgr · resmon · perfmon (contadores, recopiladores)", "Administrador de tareas, Monitor de recursos y Monitor de rendimiento, con contadores y conjuntos de recopiladores de datos."),
    ("Sysinternals: Process Monitor, Autoruns, TCPView, PsTools", "Las herramientas Sysinternals, de Mark Russinovich: Process Explorer, Process Monitor, Autoruns, TCPView y PsTools."),
    ("tasklist · taskkill · Get-Process · Stop-Process", "Desde la línea de órdenes: tasklist y taskkill, o Get-Process y Stop-Process."),
    ("Registros: Aplicación, Seguridad, Instalación, Sistema", "El Visor de eventos tiene los registros de Windows: Aplicación, Seguridad, Instalación, Sistema y Eventos reenviados. Niveles: crítico, error, advertencia, información y detallado."),
    ("WEF · Get-WinEvent · Sysmon · HKU, HKCR, HKCC", "Los eventos se centralizan con el reenvío de eventos, WEF; se consultan con Get-WinEvent; y Sysmon registra la actividad para detectar amenazas. En el Registro: HKU, todos los perfiles; HKCR, asociaciones de ficheros y clases COM; y HKCC, el perfil de hardware actual.")])

ex("Shell y scripts", "2.8 Automatización", "Más órdenes del shell",
   "Más órdenes básicas del shell que hay que dominar.",
   [("ls · cd · pwd · cp · mv · rm · mkdir · touch", "Ficheros: ls, cd, pwd, cp, mv, rm, mkdir, rmdir y touch."),
    ("cat · less · head · tail -f · cut · sort · uniq · wc", "Texto: cat, less y more para ver; head y tail, con tail guion efe para seguir un registro; y cut, sort, uniq, wc, tr y diff para procesar."),
    ("find (nombre, tipo, tamaño, fecha, permisos) · locate", "find busca por nombre, tipo, tamaño, fecha o permisos; locate busca en una base de datos indexada."),
    ("PATH · HOME · export · env · gzip · bzip2 · xz", "Variables de entorno como PATH, HOME y USER, con export y env. Compresión: gzip, bzip2, xz y zip. Editores: vi o vim, nano y emacs."),
    ("if · case · for · while · until · funciones", "En los scripts: if, case, for, while y until, funciones, parámetros como dólar arroba y dólar almohadilla. Y rsync sincroniza copiando solo los cambios.")])

ex("PowerShell", "2.8 Automatización", "Más PowerShell y otras herramientas",
   "Completamos la automatización.",
   [("Get-ChildItem · Copy-Item · Select-Object · Sort-Object", "Más cmdlets: Get-ChildItem, Copy-Item, Remove-Item, Select-Object, Sort-Object, ForEach-Object, Get-Command y Get-Member."),
    ("Alias (ls, dir, cd) · módulos ActiveDirectory, Az, Graph", "PowerShell tiene alias como ls, dir o cd, y módulos como ActiveDirectory, Hyper-V, Az para Azure y Microsoft Graph. Los scripts tienen extensión punto pe ese uno."),
    ("Clave para AD, Exchange, Microsoft 365 y Azure", "Es la herramienta fundamental para administrar Windows Server, Active Directory, Exchange, Microsoft 365 y Azure."),
    ("Python (Paramiko, Fabric) · Perl", "Python se usa mucho en sistemas y redes, con bibliotecas como Paramiko o Fabric. Perl es histórico."),
    ("Ansible (sin agente, YAML) · Puppet · Chef · Salt · Terraform", "Gestión de la configuración: Ansible, sin agente, por SSH o WinRM, con playbooks en YAML; Puppet, Chef y SaltStack; y la infraestructura como código con Terraform.")])

ex("Servicios de directorio y LDAP", "2.9 Directorio", "Modelo de datos de LDAP",
   "Veamos el modelo de datos de LDAP con más detalle.",
   [("DIT de entradas · DN formado por RDN", "Las entradas forman el DIT, el árbol de información del directorio. El DN se compone de los RDN, nombres distinguidos relativos, desde la entrada hasta la raíz."),
    ("Atributos: cn, sn, uid, mail, ou, o, dc, c", "Atributos habituales: ce ene, nombre común; ese ene, apellido; uid; mail; o u, unidad organizativa; o, organización; de ce, componente de dominio; y ce, país."),
    ("objectClass: person, inetOrgPerson, groupOfNames · esquema", "Cada entrada pertenece a clases de objetos, como person, organizationalPerson, inetOrgPerson o groupOfNames, definidas en el esquema."),
    ("Filtro: (&(objectClass=person)(sn=López))", "Las búsquedas usan filtros en notación prefija, por ejemplo: y lógico de objectClass igual a person y ese ene igual a López."),
    ("StartTLS · compare · modifyDN · unbind · FreeIPA", "También se puede cifrar con StartTLS sobre el trescientos ochenta y nueve. Otras operaciones: compare, modifyDN y unbind. Y FreeIPA, base de Red Hat Identity Management, integra directorio, Kerberos, DNS y autoridad de certificación.")])

ex("Active Directory: estructura", "2.9 Directorio", "Objetos, esquema, sitios y catálogo global",
   "Completemos la estructura de Active Directory.",
   [("Objetos: usuarios, grupos, equipos, impresoras, contactos", "Los objetos de AD son usuarios, grupos, equipos, impresoras, carpetas compartidas y contactos, cada uno con sus atributos."),
    ("Esquema extensible (por ejemplo, al instalar Exchange)", "El esquema define las clases y atributos, y es extensible, por ejemplo al instalar Exchange."),
    ("Confianzas transitivas y bidireccionales en el bosque", "Dentro de un bosque, los dominios se unen por relaciones de confianza transitivas y bidireccionales."),
    ("RODC: sedes con menor seguridad física", "Los controladores de solo lectura, RODC, se colocan en sedes con menor seguridad física."),
    ("Sitios: optimizan la replicación · GC: inicio con UPN", "Los sitios optimizan la replicación entre ubicaciones y dirigen a los clientes al controlador más cercano. El catálogo global permite buscar en todo el bosque e iniciar sesión con el UPN, el nombre principal de usuario.")])

ex("Kerberos, DNS y GPO", "2.9 Directorio", "Directivas de grupo en detalle",
   "Las GPO son una de las partes más preguntadas de Active Directory.",
   [("Seguridad, escritorio, software, scripts, unidades de red", "Con las GPO se configura la seguridad, como contraseñas, bloqueo, auditoría, derechos de usuario, BitLocker o cortafuegos; el escritorio y las aplicaciones; el despliegue de software; scripts de inicio y cierre de sesión; unidades de red e impresoras; y plantillas administrativas."),
    ("Se vinculan a sitios, dominios y OU", "Se vinculan a sitios, dominios y unidades organizativas."),
    ("Bloquear herencia · Exigir (enforced) · filtrado", "Se puede bloquear la herencia en una OU, marcar una GPO como exigida para que no se pueda sobrescribir, y filtrar por grupos de seguridad o por WMI."),
    ("gpedit.msc (locales) · zonas DNS integradas en AD", "Las directivas locales se editan con gpedit punto msc. Y el DNS de AD suele usar zonas integradas en el directorio."),
    ("Kerberos: autenticación mutua y SSO · NTLM en retirada", "Kerberos ofrece autenticación mutua, inicio de sesión único y no envía contraseñas por la red. Microsoft ha anunciado la retirada progresiva de NTLM.")])

ex("Grupos, nube y seguridad de AD", "2.9 Directorio", "Herramientas y defensa de AD",
   "Para terminar el directorio, herramientas y más medidas de seguridad.",
   [("dsa.msc · Sitios y servicios · Dominios y confianzas", "Herramientas: Usuarios y equipos de Active Directory, dsa punto msc; Sitios y servicios; Dominios y confianzas; y el Centro de administración de Active Directory."),
    ("Get-ADUser · New-ADUser · Search-ADAccount", "En PowerShell, el módulo ActiveDirectory: Get-ADUser, New-ADUser, Set-ADUser, Get-ADGroupMember y Search-ADAccount."),
    ("dcdiag · repadmin (replicación) · ntdsutil", "Diagnóstico: dcdiag, repadmin para la replicación y ntdsutil. Y AD RMS gestiona los derechos sobre documentos."),
    ("Entra Connect: hash, paso a través o federación", "La sincronización con Entra ID puede hacerse con hash de contraseñas, autenticación de paso a través o federación. Los equipos pueden estar unidos a Entra o de forma híbrida."),
    ("DCSync · Usuarios protegidos · firma LDAP y SMB · krbtgt", "Otro ataque es DCSync. Más defensas: el grupo Usuarios protegidos, deshabilitar NTLM versión uno y SMB versión uno, firmar LDAP y SMB, cambiar periódicamente la contraseña de krbtgt, Microsoft Defender for Identity y planes de recuperación del bosque.")])

ex("Monitorización y rendimiento", "2.10 Supervisión", "Indicadores y ajuste en detalle",
   "Más detalles sobre indicadores y ajuste del rendimiento.",
   [("Memoria: libre, caché, búferes, swap", "En memoria se vigilan la libre, la usada en caché y en búferes, y el intercambio."),
    ("Disco: ocupación, i-nodos, IOPS, latencia, colas", "En disco: ocupación, i-nodos libres, operaciones por segundo, latencia y colas. En red: ancho de banda, errores y conexiones."),
    ("PRTG · Azure Monitor · Datadog · node_exporter", "Más herramientas: PRTG, Azure Monitor, Datadog y Elastic. Prometheus recoge métricas con exportadores como node_exporter."),
    ("vm.swappiness · /etc/security/limits.conf · E/S", "Ajustes típicos: vm punto swappiness en sysctl, los límites de ficheros abiertos y procesos en limits punto conf, y los planificadores de entrada y salida."),
    ("HA: balanceo, redundancia, migración en caliente", "Y la alta disponibilidad se completa con balanceo de carga, redundancia de componentes y migración en caliente de máquinas virtuales.")])

ex("Bastionado (hardening)", "2.11 Bastionado", "Más medidas de bastionado",
   "Más medidas concretas de bastionado.",
   [("Cuentas y contraseñas por defecto fuera", "Eliminar o deshabilitar cuentas por defecto y cambiar las contraseñas por defecto."),
    ("firewall-cmd: zonas y servicios", "firewalld se gestiona con firewall-cmd, mediante zonas y servicios."),
    ("Contraseña de firmware y del cargador de arranque", "Proteger el arranque también con contraseña del firmware y del cargador de arranque."),
    ("RDP con NLA, restringido y sin exposición a Internet", "El Escritorio remoto, con autenticación a nivel de red, NLA, restringido y nunca expuesto directamente a Internet. Y restringir los soportes extraíbles."),
    ("Credential Guard (VBS) · Defender for Endpoint", "Credential Guard protege las credenciales con seguridad basada en virtualización. Ejemplos de EDR: Microsoft Defender for Endpoint, CrowdStrike y SentinelOne.")])

ex("Guías y medidas del ENS", "2.11 Bastionado", "Diagnóstico de red y tipos de ataque",
   "Dos últimos apuntes de la administración que aparecen en las preguntas.",
   [("ip (sustituye a ifconfig y route) · ss / netstat", "Red: la orden ip sustituye a ifconfig y route; ss y netstat muestran conexiones y puertos."),
    ("ping · traceroute · dig · nslookup", "ping comprueba la conectividad, traceroute la ruta, y dig y nslookup consultan el DNS."),
    ("Ataques (DARPA/KDD): DoS · Probe · R2L · U2R", "La clasificación de ataques de DARPA y KDD distingue cuatro categorías: DoS, denegación de servicio; Probe, exploración; R dos L, acceso remoto no autorizado; y U dos R, de usuario a root, es decir, escalada a superusuario.")])

ex("Servidores web y de aplicaciones", "3.1 Software de base", "Administrar servidores web y de aplicaciones",
   "Más detalle sobre la administración de servidores web y de aplicaciones.",
   [("Apache: httpd.conf / apache2.conf · mod_proxy", "Apache se configura en httpd punto conf o apache2 punto conf, con módulos como mod_proxy."),
    ("Nginx: bloques server y location", "Nginx se configura con bloques server y location. Otro servidor es LiteSpeed."),
    ("Cabeceras de seguridad, logs, compresión, caché", "En todos ellos: cabeceras de seguridad, registros de acceso y de errores, compresión, caché y límites."),
    ("Open Liberty · Payara · Kestrel · Node.js · PHP-FPM", "Otros servidores y entornos: Open Liberty y Payara en Java; IIS con ASP punto NET y Kestrel en punto NET; Node punto js, PHP-FPM, y Gunicorn o uWSGI en Python."),
    ("Pools de conexiones · JMS · GC · hilos · JMX", "Se administran fuentes de datos y pools de conexiones, colas JMS, el recolector de basura, los hilos, la seguridad con realms y TLS, las sesiones y la monitorización con JMX.")])

ex("Middleware y otros servicios", "3.1 Software de base", "Más software de base",
   "Otras piezas de software de base y sus tareas de administración.",
   [("Ficheros e impresión · correo (Postfix, Exchange)", "Servidores de ficheros e impresión, y de correo como Postfix o Exchange."),
    ("DNS de Windows · ntpd · W32Time · Xen · Nutanix AHV", "El DNS de Windows; ntpd y el servicio de hora de Windows, W32Time; y los hipervisores Xen y Nutanix AHV."),
    ("Compiladores, intérpretes, JRE/JDK, .NET, drivers", "También son software de base los compiladores, intérpretes, bibliotecas y entornos de ejecución, como JRE, JDK o los runtimes de punto NET y Python, y los controladores y el firmware."),
    ("Tareas: guías CCN/CIS, versiones, licencias, CMDB", "Tareas comunes: instalar según las guías del fabricante y de seguridad, gestionar versiones y migraciones antes del fin del soporte, licencias, documentación en la CMDB y gestión de cambios e incidencias con ITIL."),
    ("Cuentas de servicio mínimas · gestión de secretos", "Y en seguridad: cuentas de servicio con mínimos privilegios, gestión de secretos, registro y auditoría.")])

ex("Ciclo de vida y licencias", "3.2 Ciclo de vida", "Software libre y retirada",
   "Cerramos con el software libre y la retirada del software.",
   [("Ventajas: independencia, sin licencias, código auditable", "Ventajas del software libre: independencia del proveedor, ausencia de costes de licencia, transparencia del código, que se puede auditar, y comunidad."),
    ("Consideraciones: soporte, SBOM, cumplir la licencia", "A considerar: necesidad de soporte, comercial o interno; vigilar las vulnerabilidades de las dependencias con un SBOM; y cumplir las licencias: GPL, LGPL, Apache, MIT, BSD o EUPL."),
    ("Microsoft: Modern Lifecycle y Fixed Lifecycle", "Microsoft tiene dos políticas: Modern Lifecycle, para servicios de actualización continua, y Fixed Lifecycle, con cinco más cinco años."),
    ("Retirada: desinstalar, borrado seguro, baja de licencias", "La retirada incluye la desinstalación, la eliminación segura de los datos y la baja de las licencias."),
    ("Acuerdos con Microsoft, Oracle, IBM, Red Hat, VMware", "Y en la AGE hay acuerdos centralizados con los grandes fabricantes, como Microsoft, Oracle, IBM, Red Hat o VMware, además de la declaración de servicios compartidos.")])
