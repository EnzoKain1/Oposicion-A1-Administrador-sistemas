exec(open('/home/claude/video/script.py').read())
exec(open('/home/claude/video/extra.py').read())
base = list(S)
for after, scn in X:
    idx = max(i for i, s in enumerate(base) if s['title'] == after)
    # insertar tras la última escena ya colocada después de 'after' con la misma sección
    base.insert(idx + 1, scn)
cut = next(i for i, s in enumerate(base) if s['title'] == "Discos y servicios de almacenamiento en Windows")
p1 = base[:cut + 1]; p2 = base[cut + 1:]
p1[0] = dict(p1[0], intro=p1[0]['intro'] + " El tema es largo, así que lo he dividido en dos vídeos. Esta es la primera parte.",
             items=[("Parte 1: SO, arranque, usuarios, permisos, almacenamiento", "En esta primera parte veremos el sistema operativo y el software de base, y la administración del sistema hasta el almacenamiento."),
                    ("Parte 2: paquetes, procesos, scripts, AD, bastionado", "En la segunda, los paquetes y los parches, los procesos y las tareas, la automatización, los servicios de directorio, la supervisión, el bastionado y el resto del software de base.")])
p1.append(dict(sec="Fin de la parte 1", title="Repaso de la primera parte", intro="Hacemos un repaso rápido de la primera parte.",
    items=[("Núcleo: monolítico (Linux), micronúcleo, híbrido (Windows)", "Linux tiene un núcleo monolítico modular; Mach, Minix y QNX son micronúcleos; y Windows y macOS son híbridos."),
           ("UEFI + GPT → GRUB 2 → núcleo + initramfs → systemd (PID 1)", "El arranque: u e efe i con GPT, GRUB dos, el núcleo con el initramfs y systemd como pid uno."),
           ("passwd (todos) · shadow (solo root) · UID 0 = root", "Usuarios: passwd lo leen todos, shadow solo root, y root tiene el UID cero."),
           ("rwx = 4-2-1 · SUID 4000 · SGID 2000 · sticky 1000", "Permisos: cuatro, dos, uno, y los especiales cuatro mil, dos mil y mil. En Windows, entre NTFS y recurso compartido manda el más restrictivo."),
           ("XFS en RHEL · LVM: PV → VG → LV", "Y almacenamiento: XFS por defecto en RHEL, y LVM con volúmenes físicos, grupos y volúmenes lógicos. Nos vemos en la segunda parte.")]))
p2.insert(0, dict(sec="Tema IV.1 · Parte 2", title="Administración del SO y del software de base (II)",
    intro="Bienvenido a la segunda parte del tema uno del bloque cuatro. Seguimos con la administración del sistema operativo.",
    items=[("2.6 a 2.8: software, procesos, tareas y automatización", "Veremos la gestión del software y de los parches, los procesos, servicios y tareas, y la automatización con bash y PowerShell."),
           ("2.9: LDAP y Active Directory", "Después, los servicios de directorio: LDAP y Active Directory, una parte muy preguntada."),
           ("2.10-2.11 y 3: supervisión, bastionado, software de base", "Y terminaremos con la supervisión, el bastionado y la administración del resto del software de base.")]))
PARTS = {1: p1, 2: p2}
