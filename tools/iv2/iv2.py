# Guion del tema IV.2: Administración de bases de datos
TCODE = 'IV.2'; TL1 = 'Administración de'; TL2 = 'bases de datos'
P1 = []; P2 = []
def sc(L, sec, title, intro, items): L.append(dict(sec=sec, title=title, intro=intro, items=items))

# ======================= PARTE 1 =======================
sc(P1, "Tema IV.2", "Administración de bases de datos",
   "Hola. Empezamos el tema dos del bloque cuatro: la administración de bases de datos. Es un tema muy preguntado, sobre todo la arquitectura de Oracle, las copias de seguridad y la alta disponibilidad. Lo he dividido en dos vídeos.",
   [("Parte 1: el SGBD, los principales productos, el DBA y las estructuras de almacenamiento", "En esta primera parte veremos qué es un sistema gestor de bases de datos, los principales productos, el administrador de bases de datos y sus funciones, y las estructuras físicas y lógicas, con Oracle como ejemplo."),
    ("Parte 2: rendimiento, copias, alta disponibilidad, seguridad y otras tareas", "En la segunda, la supervisión y el ajuste del rendimiento, las copias de seguridad y la recuperación, la alta disponibilidad, la seguridad y otras tareas de administración.")])

sc(P1, "1.1 El SGBD", "Qué es un SGBD",
   "Un sistema de gestión de bases de datos, o ese ge be de, es el conjunto de programas que permite definir, crear, mantener, consultar y controlar el acceso a las bases de datos.",
   [("Interfaz independiente del almacenamiento físico", "Ofrece a usuarios y aplicaciones una interfaz para trabajar con los datos de forma independiente de cómo se guardan físicamente."),
    ("Garantiza integridad, seguridad, concurrencia y recuperación", "Y garantiza su integridad, su seguridad, la consistencia ante el acceso concurrente de muchos usuarios y la recuperación ante fallos."),
    ("Arquitectura ANSI/SPARC: externo, conceptual, interno", "Sigue la arquitectura de tres niveles ANSI SPARC: externo, conceptual e interno, que da independencia lógica y física de los datos.")])

sc(P1, "1.1 El SGBD", "Funciones del SGBD",
   "Las funciones del SGBD, según Codd, se agrupan así.",
   [("Definición: DDL (CREATE, ALTER, DROP) y diccionario", "Definición de los datos, con el lenguaje de definición, de de ele: CREATE, ALTER y DROP, y la gestión del diccionario de datos o catálogo, con los metadatos."),
    ("Manipulación: DML (SELECT, INSERT, UPDATE, DELETE, MERGE)", "Manipulación, con el lenguaje de manipulación, de eme ele: SELECT, INSERT, UPDATE, DELETE y MERGE, apoyado por un optimizador de consultas."),
    ("Control: DCL (GRANT, REVOKE) · TCL (COMMIT, ROLLBACK)", "Control de los datos: seguridad con el de ce ele, GRANT y REVOKE; integridad con restricciones; concurrencia con transacciones ACID, con el te ce ele, COMMIT, ROLLBACK y SAVEPOINT; y recuperación ante fallos con el registro de transacciones."),
    ("Almacenamiento eficiente: bloques, buffer, índices", "Almacenamiento y acceso eficiente: ficheros, bloques o páginas, memoria intermedia e índices."),
    ("Utilidades: copias, cargas, estadísticas, monitorización", "Y utilidades de administración: copias de seguridad, carga y descarga de datos, reorganización, estadísticas y monitorización.")])

sc(P1, "1.1 El SGBD", "Componentes de un SGBD relacional",
   "Por dentro, un SGBD relacional tiene estos componentes.",
   [("Procesador de consultas: analizador + optimizador + motor", "El procesador de consultas: analizador sintáctico y semántico, optimizador y motor de ejecución."),
    ("Optimizador basado en costes (CBO) con estadísticas · RBO en desuso", "El optimizador elige el plan de ejecución más eficiente. Hoy es basado en costes, ce be o, a partir de las estadísticas de los datos. El basado en reglas, erre be o, está en desuso."),
    ("Gestor de almacenamiento: transacciones, concurrencia, buffer pool, log", "El gestor de almacenamiento: gestiona las transacciones, la concurrencia con bloqueos o versiones, la memoria intermedia o buffer pool, los ficheros y la recuperación mediante el registro."),
    ("Diccionario de datos · interfaces ODBC, JDBC, ADO.NET", "Y el diccionario de datos y las interfaces: SQL y las API como ODBC, JDBC y ADO punto net.")])

sc(P1, "1.2 Principales SGBD", "Oracle Database",
   "Empezamos por los productos. Oracle Database, de Oracle Corporation, con primera versión comercial en mil novecientos setenta y nueve, es el SGBD comercial más extendido en las grandes organizaciones y en la Administración.",
   [("12c (2013): multiinquilino, CDB y PDB", "La versión doce ce, de dos mil trece, introdujo la arquitectura multiinquilino: una base de datos contenedora, ce de be, con bases de datos conectables, pe de be."),
    ("19c: soporte a largo plazo · 23ai (2024) → 26ai", "La diecinueve ce es la versión de soporte a largo plazo más extendida. La veintitrés a i, de dos mil veinticuatro, añade búsqueda vectorial y funciones de inteligencia artificial, y en dos mil veinticinco evolucionó como Oracle AI Database veintiséis a i."),
    ("Enterprise · Standard Edition 2 · Express · Free", "Ediciones: Enterprise, Standard Edition dos, Express, gratuita y limitada, y Free."),
    ("RAC · Data Guard · ASM · RMAN · Exadata · GoldenGate", "Tecnologías clave: RAC, varias instancias sobre una misma base de datos; Data Guard, bases de datos en espera; ASM, gestión automática del almacenamiento; erre man, copias y recuperación; Exadata, hardware y software integrados; y GoldenGate, replicación lógica."),
    ("PL/SQL · SQL*Plus · SQL Developer · OEM · Data Pump", "Su lenguaje procedimental es pe ele ese cu ele. Herramientas: SQL Plus, SQL Developer, Enterprise Manager, Data Pump con expdp e impdp, y SQL Loader.")])

sc(P1, "1.2 Principales SGBD", "Microsoft SQL Server e IBM Db2",
   "Microsoft SQL Server nació en mil novecientos ochenta y nueve, originalmente con Sybase, y está muy extendido en entornos Windows y punto net.",
   [("2017: primera en Linux · 2019 · 2022 · 2025", "La versión dos mil diecisiete fue la primera disponible en Linux y contenedores. Después, dos mil diecinueve, dos mil veintidós y dos mil veinticinco, con capacidades vectoriales."),
    ("Express: gratuita, 10 GB por base de datos · Developer", "Ediciones: Enterprise, Standard, Web, Express, gratuita con un límite de diez gigas por base de datos, y Developer, gratuita para desarrollo."),
    ("Always On AG · FCI · log shipping · TDE · Query Store", "Tecnologías: grupos de disponibilidad Always On, instancias de clúster de conmutación por error, trasvase de registros, replicación, TDE, Always Encrypted, Query Store, In-Memory OLTP e índices columnstore."),
    ("T-SQL · SSMS · sqlcmd · SQL Server Agent", "Su lenguaje es T-SQL, Transact SQL. Herramientas: SQL Server Management Studio, sqlcmd y el Agente de SQL Server para tareas programadas. Azure Data Studio se retiró en dos mil veintiséis en favor de Visual Studio Code."),
    ("IBM Db2 (1983, de System R) · SAP HANA · Teradata", "IBM Db2, de mil novecientos ochenta y tres, desciende de System R, el primer SGBD que implementó SQL; se usa mucho en mainframes, banca y seguros. Otros: SAP HANA, en memoria y columnar, Teradata, Informix y Sybase ASE.")])

sc(P1, "1.2 Principales SGBD", "PostgreSQL",
   "PostgreSQL nace del proyecto POSTGRES de Michael Stonebraker en Berkeley, en mil novecientos ochenta y seis, y se llama PostgreSQL desde mil novecientos noventa y seis.",
   [("Objeto-relacional, libre (licencia tipo BSD/MIT)", "Es un SGBD objeto relacional de código abierto, con licencia propia parecida a BSD o MIT, muy avanzado, robusto y extensible."),
    ("MVCC · JSONB · PostGIS · pgvector · índices GIN, GiST, BRIN", "Ofrece MVCC, transacciones ACID completas, tipos avanzados como JSONB, arrays o rangos, extensiones como PostGIS para datos geográficos o pgvector para búsqueda vectorial, y muchos tipos de índices: B-tree, Hash, GiST, GIN y BRIN."),
    ("Una versión al año: 17 (2024), 18 (2025) · 5 años de soporte", "Publica una versión principal al año, la diecisiete en dos mil veinticuatro y la dieciocho en septiembre de dos mil veinticinco, con cinco años de soporte cada una."),
    ("psql · pgAdmin · pg_dump · pgBackRest · Patroni · PgBouncer", "Herramientas: psql, pgAdmin, pg_dump y pg_restore, pg_basebackup, pgBackRest y Barman para copias, Patroni para alta disponibilidad y PgBouncer para agrupar conexiones."),
    ("Alternativa creciente en las Administraciones y en la nube", "Su uso crece mucho en las Administraciones y en la nube, con Amazon Aurora, Azure o Google Cloud, como alternativa a los SGBD comerciales.")])

sc(P1, "1.2 Principales SGBD", "MySQL, MariaDB, SQLite y la nube",
   "Vamos con el resto de productos de código abierto.",
   [("MySQL (1995) → Sun (2008) → Oracle (2010) · GPL", "MySQL nació en Suecia en mil novecientos noventa y cinco; lo compró Sun en dos mil ocho y, con ella, Oracle en dos mil diez. Licencia GPL y comercial. Es el más usado en la web, en la pila LAMP."),
    ("InnoDB por defecto desde 5.5 · MyISAM sin transacciones", "Su motor principal es InnoDB, por defecto desde la cinco punto cinco: transaccional, con bloqueo por fila y claves ajenas. El antiguo MyISAM no tiene transacciones y bloquea tablas enteras. Versiones: ocho punto cero, sin soporte desde abril de dos mil veintiséis, y ocho punto cuatro LTS."),
    ("MariaDB (2009, Monty Widenius) · Galera multimaestro", "MariaDB es la bifurcación creada en dos mil nueve por Monty Widenius, creador de MySQL, tras la compra por Oracle. Incluye el clúster Galera, con replicación síncrona multimaestro."),
    ("SQLite: embebido, sin servidor, un fichero, el más desplegado", "SQLite es un SGBD embebido en una biblioteca, sin servidor, que guarda la base de datos en un único fichero. Es el SGBD más desplegado del mundo: navegadores, móviles y aplicaciones."),
    ("DBaaS: RDS, Aurora, Azure SQL · responsabilidad compartida", "En la nube, las bases de datos como servicio: Amazon RDS y Aurora, Azure SQL Database, Cosmos DB, Google Cloud SQL o Spanner. El proveedor se encarga de instalación, parches, copias y alta disponibilidad, pero el cliente sigue respondiendo del diseño, la seguridad y el rendimiento: modelo de responsabilidad compartida.")])

sc(P1, "2.1 El DBA", "El administrador de bases de datos",
   "El administrador de bases de datos, o de be a, es la persona o equipo responsable de la gestión técnica de las bases de datos, garantizando su disponibilidad, rendimiento, integridad, seguridad y recuperabilidad.",
   [("DA (administrador de datos): el dato como recurso de negocio", "No hay que confundirlo con el administrador de datos, de a: responsable de los datos como recurso de la organización desde el punto de vista del negocio: políticas, estándares, modelo de datos corporativo, calidad y gobierno del dato."),
    ("DBA: aspectos técnicos de implementación y operación", "El de be a se ocupa de los aspectos técnicos de la implementación y operación de las bases de datos."),
    ("Gobierno del dato: CDO, data owners, data stewards", "En el gobierno del dato actual aparecen el Chief Data Officer, los propietarios de los datos y los custodios o data stewards."),
    ("Tipos: de sistemas, de desarrollo, de almacenes · DBRE", "Tipos de de be a: de sistemas u operativo, que instala, hace copias y vigila el rendimiento; de desarrollo o aplicaciones, que diseña y optimiza consultas; arquitecto de datos y de almacenes de datos; y el ingeniero de fiabilidad de bases de datos, de be erre e, con enfoque SRE.")])

sc(P1, "2.2 Funciones del DBA", "Funciones del DBA (I)",
   "Las funciones del de be a son muchas. Empecemos por las primeras.",
   [("Planificación, diseño físico y dimensionamiento", "Planificación y diseño: participa en el diseño lógico y sobre todo en el físico, con tipos de datos, índices, particionamiento y ubicación de ficheros; dimensiona volumen, crecimiento, usuarios y recursos; y elige el SGBD, la edición y el licenciamiento."),
    ("Instalación y parámetros: memoria, UTF-8, conexiones", "Instalación y configuración: instala el software y sus parches, crea instancias y bases de datos y configura los parámetros de memoria, procesos, conexiones y el juego de caracteres UTF ocho."),
    ("Puertos: Oracle 1521 · SQL Server 1433 · PostgreSQL 5432 · MySQL 3306", "Y la red. Los puertos por defecto son pregunta clásica: Oracle, mil quinientos veintiuno; SQL Server, mil cuatrocientos treinta y tres; PostgreSQL, cinco mil cuatrocientos treinta y dos; MySQL, tres mil trescientos seis; y MongoDB, veintisiete mil diecisiete."),
    ("Almacenamiento: tablespaces, ficheros, logs, particiones", "Gestión del almacenamiento: espacios de tablas, ficheros de datos y de registro, ficheros de control, espacio, fragmentación, particionamiento, compresión y archivado."),
    ("Seguridad: usuarios, roles, privilegios, auditoría, cifrado", "Y seguridad: usuarios y roles, privilegios con mínimo privilegio, autenticación integrada con Kerberos o LDAP, auditoría, cifrado, enmascaramiento y parches, cumpliendo el ENS y el RGPD.")])

sc(P1, "2.2 Funciones del DBA", "Funciones del DBA (II)",
   "Seguimos con el resto de funciones.",
   [("Copias de seguridad y pruebas de restauración", "Define e implanta la estrategia de copias de seguridad y los procedimientos de recuperación, y los verifica con pruebas de restauración periódicas."),
    ("Alta disponibilidad según RTO y RPO", "Diseña la alta disponibilidad y la recuperación ante desastres: replicación, clústeres, bases en espera y conmutación por error, según los objetivos de erre te o y erre pe o."),
    ("Supervisión y ajuste del rendimiento", "Supervisa y ajusta el rendimiento: cuellos de botella, consultas, índices, configuración y estadísticas del optimizador."),
    ("Cambios versionados: Flyway, Liquibase, CI/CD", "Gestiona los cambios de forma controlada, con scripts de migración versionados en herramientas como Flyway o Liquibase integradas en CI CD: es el DevOps de bases de datos. Y planifica las actualizaciones antes del fin del soporte."),
    ("Cargas, ETL, archivado · automatización: Agent, Scheduler, pg_cron", "Además: carga, exportación e importación de datos, integración con ETL o captura de cambios, archivado y purga, incidencias, documentación y automatización con el Agente de SQL Server, Oracle Scheduler, pg_cron o cron.")])

sc(P1, "2.3 Estructuras (Oracle)", "Instancia frente a base de datos",
   "Pasamos a la parte más preguntada: las estructuras de Oracle. Lo primero es distinguir instancia y base de datos.",
   [("Instancia = memoria (SGA + PGA) + procesos", "La instancia es el conjunto de estructuras de memoria, la SGA y la PGA, y de procesos en segundo plano."),
    ("Base de datos = ficheros físicos en disco", "La base de datos es el conjunto de ficheros físicos en el disco."),
    ("La instancia monta y abre la base de datos", "Una instancia monta y abre una base de datos."),
    ("RAC: varias instancias, una base de datos", "Y en RAC, varias instancias, en distintos servidores, acceden a la misma base de datos.")])

sc(P1, "2.3 Estructuras (Oracle)", "Memoria: SGA y PGA",
   "Veamos la memoria de la instancia.",
   [("SGA: memoria compartida de la instancia", "La SGA, System Global Area, es la memoria compartida por todos los procesos."),
    ("Database buffer cache: bloques de datos leídos", "Contiene la caché de la memoria intermedia, database buffer cache, con los bloques de datos leídos del disco."),
    ("Shared pool: library cache (SQL y planes) + caché del diccionario", "El shared pool, con la caché de bibliotecas, donde están las sentencias SQL ya analizadas y sus planes, y la caché del diccionario de datos."),
    ("Redo log buffer · large pool · Java pool · streams pool", "El búfer del registro de rehacer, redo log buffer, y otros como el large pool, el Java pool y el streams pool."),
    ("PGA: memoria privada de cada proceso servidor", "La PGA, Program Global Area, es en cambio memoria privada de cada proceso servidor, para ordenaciones y datos de la sesión.")])

sc(P1, "2.3 Estructuras (Oracle)", "Procesos en segundo plano",
   "Los procesos en segundo plano de Oracle son pregunta fija.",
   [("DBWn: escribe los bloques sucios en los ficheros de datos", "DBW ene, Database Writer: escribe los bloques modificados, o sucios, de la caché en los ficheros de datos."),
    ("LGWR: escribe el redo log buffer al confirmar (COMMIT)", "LGWR, Log Writer: escribe el búfer de rehacer en los ficheros de registro en línea, en particular al confirmar las transacciones."),
    ("CKPT: puntos de control", "CKPT, Checkpoint: registra los puntos de control."),
    ("SMON: recuperación de la instancia · PMON: limpia procesos caídos", "SMON, System Monitor, hace la recuperación de la instancia al arrancar tras un fallo. PMON, Process Monitor, limpia los recursos de los procesos de usuario que han fallado."),
    ("ARCn: copia los redo llenos a archivados (ARCHIVELOG)", "Y ARC ene, Archiver, copia los ficheros de registro llenos en los registros archivados, cuando la base está en modo ARCHIVELOG. Hay otros como RECO o MMON.")])

sc(P1, "2.3 Estructuras (Oracle)", "Ficheros físicos de Oracle",
   "Los ficheros que forman la base de datos son estos.",
   [("Ficheros de datos (datafiles): tablas e índices", "Ficheros de datos, datafiles: contienen los datos de las tablas y los índices."),
    ("Ficheros de control: estructura física · multiplexar", "Ficheros de control: metadatos de la estructura física, como nombre, ubicación de ficheros, secuencia del registro y puntos de control. Son imprescindibles para montar la base y deben multiplexarse en varios discos."),
    ("Redo log en línea: grupos, miembros, uso circular", "Ficheros de registro de rehacer en línea: registran todos los cambios, para la recuperación. Se organizan en grupos con miembros multiplexados y se usan de forma circular."),
    ("Redo archivados: PITR y Data Guard (ARCHIVELOG)", "Registros archivados: copias de los redo llenos, necesarios para la recuperación a un momento determinado y para Data Guard. Requieren el modo ARCHIVELOG."),
    ("SPFILE · fichero de contraseñas · alert log y trazas", "Y además el fichero de parámetros, init punto ora o SPFILE, el fichero de contraseñas, las trazas y el alert log, el registro principal de eventos y errores, que el de be a debe revisar.")])

sc(P1, "2.3 Estructuras (Oracle)", "Estructura lógica",
   "La estructura lógica va de lo grande a lo pequeño.",
   [("Tablespaces: SYSTEM, SYSAUX, UNDO, TEMP, de usuario", "La base se divide en espacios de tablas o tablespaces, cada uno con uno o varios ficheros de datos: SYSTEM con el diccionario, SYSAUX con componentes auxiliares, UNDO con los datos de deshacer, TEMP para ordenaciones, y los de usuario."),
    ("UNDO: anular, consistencia de lectura, recuperación", "El UNDO guarda los valores anteriores, que sirven para anular transacciones, dar consistencia de lectura y recuperar."),
    ("Segmento → extensiones → bloques", "Cada objeto ocupa un segmento, formado por extensiones o extents, que son conjuntos de bloques contiguos."),
    ("Bloque: unidad mínima de E/S, típicamente 8 KB", "El bloque de datos es la unidad mínima de entrada y salida, típicamente de ocho kilobytes."),
    ("Esquema = objetos de un usuario · ASSM", "Un esquema es el conjunto de objetos propiedad de un usuario, y en Oracle cada usuario tiene su esquema con el mismo nombre. Hoy se usan tablespaces gestionados localmente y la gestión automática del espacio, ASSM.")])

sc(P1, "2.3 Estructuras (Oracle)", "Diccionario de datos",
   "El diccionario de datos es el conjunto de tablas y vistas de solo lectura con los metadatos.",
   [("USER_: objetos del usuario", "Las vistas USER guion bajo muestran los objetos del usuario."),
    ("ALL_: objetos accesibles", "Las ALL guion bajo, los objetos a los que el usuario tiene acceso."),
    ("DBA_: todos (DBA_TABLES, DBA_USERS, DBA_DATA_FILES)", "Las DBA guion bajo, todos los objetos de la base, para los administradores, como DBA_TABLES, DBA_USERS o DBA_DATA_FILES."),
    ("V$: vistas dinámicas (V$SESSION, V$SQL, V$LOCK)", "Y las vistas dinámicas de rendimiento, V dólar, como V dólar SESSION, V dólar SQL o V dólar LOCK, muestran el estado actual de la instancia."),
    ("Estándar: INFORMATION_SCHEMA · PostgreSQL: pg_catalog", "En SQL estándar existe INFORMATION_SCHEMA, y en PostgreSQL el pg_catalog.")])

sc(P1, "2.3 Estructuras (Oracle)", "Arranque y parada de Oracle",
   "Los estados de arranque y los modos de parada caen mucho.",
   [("NOMOUNT: parámetros, SGA y procesos", "NOMOUNT: se inicia la instancia: se lee el fichero de parámetros, se reserva la SGA y arrancan los procesos. Sirve para crear la base o recrear los ficheros de control."),
    ("MOUNT: se leen los ficheros de control", "MOUNT: se leen los ficheros de control. Sirve para la recuperación, para activar ARCHIVELOG o renombrar ficheros de datos."),
    ("OPEN: datos y redo abiertos, disponible", "OPEN: se abren los ficheros de datos y de registro y la base está disponible."),
    ("SHUTDOWN NORMAL · TRANSACTIONAL · IMMEDIATE", "Paradas: NORMAL espera a que se desconecten todos; TRANSACTIONAL espera a que terminen las transacciones en curso; IMMEDIATE anula las transacciones en curso y desconecta: es la parada limpia habitual."),
    ("ABORT: como un corte de luz → recuperación al arrancar", "Y ABORT es inmediata, sin punto de control ni anular transacciones, como un corte de luz: exige la recuperación de la instancia en el siguiente arranque.")])

sc(P1, "2.3 Otros SGBD", "SQL Server: bases y ficheros",
   "Veamos las equivalencias en SQL Server. Una instancia contiene varias bases de datos.",
   [("master: configuración e inicios de sesión", "Bases del sistema: master, con la configuración de la instancia y los inicios de sesión;"),
    ("model: plantilla · msdb: Agente y copias · tempdb: temporal", "model, plantilla de las nuevas bases; msdb, tareas del Agente e historial de copias; y tempdb, objetos temporales, que se recrea en cada arranque."),
    ("Ficheros: .mdf, .ndf (filegroups) · log .ldf", "Cada base tiene ficheros de datos, el punto mdf principal y los punto ndf secundarios, agrupados en grupos de ficheros, y su registro de transacciones, punto ldf."),
    ("Páginas de 8 KB · extensiones de 8 páginas (64 KB) · esquema dbo", "Los datos se guardan en páginas de ocho kilobytes, agrupadas en extensiones de ocho páginas, sesenta y cuatro kilobytes. Los objetos van en esquemas, dbo por defecto.")])

sc(P1, "2.3 Otros SGBD", "Modelos de recuperación de SQL Server",
   "Los modelos de recuperación de SQL Server son pregunta típica.",
   [("Simple: el log se trunca solo · sin PITR", "Simple: el registro se trunca automáticamente. No permite copias del registro ni recuperar a un momento determinado."),
    ("Completo (full): copia del log · PITR · necesario para AG", "Completo: se conserva todo el registro hasta hacer copia del registro. Permite recuperar a un momento determinado y es necesario para el trasvase de registros y los grupos de disponibilidad."),
    ("Registro masivo (bulk-logged): registro mínimo", "Por medio de registros de operaciones masivas, bulk-logged: registro mínimo de las operaciones masivas.")])

sc(P1, "2.3 Otros SGBD", "PostgreSQL y MySQL por dentro",
   "Y las estructuras de PostgreSQL y MySQL.",
   [("PostgreSQL: clúster (PGDATA) con bases y esquemas", "En PostgreSQL, un clúster de bases de datos es una instancia del servidor con su directorio PGDATA, y contiene varias bases, cada una con esquemas, public por defecto. Los tablespaces son directorios."),
    ("WAL + archivado → PITR y replicación", "El WAL, registro de escritura anticipada, y su archivado permiten la recuperación a un momento determinado y la replicación."),
    ("VACUUM: recupera tuplas muertas del MVCC · autovacuum", "VACUUM recupera el espacio de las versiones antiguas de las filas, las tuplas muertas que deja el MVCC, y con ANALYZE actualiza estadísticas. El autovacuum lo hace automáticamente."),
    ("postgresql.conf · pg_hba.conf (quién se conecta y cómo)", "Configuración: postgresql punto conf para los parámetros, y pg_hba punto conf para decidir qué clientes, desde qué direcciones, a qué bases, con qué usuarios y con qué método se conectan: scram-sha-256, md5, peer, cert o ldap."),
    ("MySQL: mysqld · binary log · slow query log · my.cnf", "En MySQL, el servidor mysqld tiene varias bases, equivalentes a esquemas; el registro binario, para replicación y recuperación a un momento; el registro de consultas lentas; el redo y undo de InnoDB; y la configuración en my punto cnf.")])

sc(P1, "Fin de la parte 1", "Repaso de la primera parte",
   "Hacemos un repaso rápido de la primera parte.",
   [("DDL · DML · DCL · TCL · optimizador basado en costes", "Funciones del SGBD: de de ele, de eme ele, de ce ele y te ce ele, con un optimizador basado en costes que usa estadísticas."),
    ("Puertos: 1521 · 1433 · 5432 · 3306", "Puertos: Oracle mil quinientos veintiuno, SQL Server mil cuatrocientos treinta y tres, PostgreSQL cinco mil cuatrocientos treinta y dos y MySQL tres mil trescientos seis."),
    ("Instancia (SGA, PGA, procesos) ≠ base de datos (ficheros)", "En Oracle, la instancia es memoria y procesos, y la base de datos son los ficheros."),
    ("DBWn · LGWR · CKPT · SMON · PMON · ARCn", "Procesos: DBW ene escribe datos, LGWR escribe el redo, CKPT puntos de control, SMON recupera la instancia, PMON limpia procesos y ARC ene archiva."),
    ("NOMOUNT → MOUNT → OPEN · Simple / Completo / Masivo", "Y el arranque NOMOUNT, MOUNT y OPEN, y los modelos de recuperación simple, completo y masivo de SQL Server. Nos vemos en la segunda parte.")])

# ======================= PARTE 2 =======================
sc(P2, "Tema IV.2 · Parte 2", "Administración de bases de datos (II)",
   "Bienvenido a la segunda parte del tema dos del bloque cuatro.",
   [("3. Supervisión y ajuste del rendimiento", "Empezamos por la supervisión y el ajuste del rendimiento."),
    ("4-5. Copias de seguridad y alta disponibilidad", "Después, las copias de seguridad y la recuperación, y la alta disponibilidad."),
    ("6-7. Seguridad y otras tareas", "Y terminamos con la seguridad de las bases de datos y otras tareas de administración.")])

sc(P2, "3.1 Monitorización", "Qué se supervisa",
   "La monitorización busca garantizar la disponibilidad y el rendimiento acordados en los acuerdos de nivel de servicio, detectar problemas de forma proactiva y planificar la capacidad.",
   [("Disponibilidad: instancia, procesos, listener, conexiones", "Se supervisa la disponibilidad de la instancia y los servicios: procesos, listener y conexiones."),
    ("Recursos: CPU, memoria, E/S (IOPS, latencia), red · espacio", "El uso de los recursos: CPU, memoria, entrada y salida, con IOPS y latencia, y red. Y el espacio: ocupación de tablespaces, ficheros y registros, y su crecimiento."),
    ("Sesiones, bloqueos, interbloqueos y esperas (wait events)", "Las sesiones y conexiones, los bloqueos e interbloqueos, y las esperas o wait events: en qué emplean el tiempo las sesiones."),
    ("Consultas más costosas · tasa de aciertos de la caché", "Las consultas más costosas por tiempo, CPU o lecturas, y la tasa de aciertos de la caché."),
    ("Copias, retraso de réplicas, alert log, trabajos, seguridad", "Y el estado de las copias de seguridad y de la replicación, con el retraso de las réplicas, los errores del registro de alertas, los trabajos programados y los eventos de seguridad.")])

sc(P2, "3.1 Monitorización", "Herramientas de monitorización",
   "Cada SGBD tiene sus herramientas.",
   [("Oracle: OEM · V$ · AWR (instantáneas cada hora) · ADDM · ASH", "Oracle: Enterprise Manager, las vistas V dólar, el AWR, que guarda instantáneas de estadísticas cada hora por defecto, el ADDM, que analiza el AWR y diagnostica problemas, y el ASH, que muestrea cada segundo las sesiones activas. Statspack es su antecesor gratuito; AWR y los asesores requieren el paquete de licencias Diagnostics and Tuning."),
    ("SQL Server: DMV · Query Store · Extended Events · DTA", "SQL Server: el Monitor de actividad, las vistas de administración dinámica o de eme uve, el Query Store con el historial de consultas y planes, los eventos extendidos, que sustituyen al Profiler, y el asistente de optimización."),
    ("PostgreSQL: pg_stat_activity · pg_stat_statements · pgBadger", "PostgreSQL: pg_stat_activity con las sesiones en curso, la extensión pg_stat_statements con las estadísticas de todas las sentencias, el registro de consultas lentas, auto_explain y pgBadger."),
    ("MySQL: performance_schema · slow query log · pt-query-digest", "MySQL: performance_schema y sys schema, SHOW PROCESSLIST, el registro de consultas lentas analizado con pt-query-digest, y Percona Monitoring and Management."),
    ("Genéricas: Zabbix, Prometheus + Grafana, Datadog", "Y herramientas genéricas como Zabbix, Nagios, Prometheus con Grafana, Datadog, SolarWinds, Redgate o las de la nube.")])

sc(P2, "3.2 Ajuste (tuning)", "Metodología del ajuste",
   "El ajuste del rendimiento es un proceso iterativo y basado en datos.",
   [("Objetivo → línea base → cuello de botella → un cambio → medir", "Se define el objetivo, se mide la situación como línea base, se identifica el cuello de botella, se aplica un solo cambio cada vez y se vuelve a medir."),
    ("Análisis por esperas y tiempo de respuesta (time-based)", "El cuello de botella se busca analizando las esperas y el tiempo de respuesta, un enfoque más fiable que las tasas de aciertos."),
    ("Prioridad: diseño → SQL → memoria → E/S → SO y hardware", "El orden de prioridad, por impacto: diseño de la aplicación y de la base, sentencias SQL, configuración de memoria, entrada y salida, y por último sistema operativo y hardware."),
    ("La mayoría de problemas: SQL ineficiente y mal diseño", "La mayoría de problemas de rendimiento se deben a SQL ineficiente y a mal diseño, no a la configuración del servidor.")])

sc(P2, "3.2 Ajuste (tuning)", "El plan de ejecución",
   "Ajustar sentencias empieza por analizar su plan de ejecución: la secuencia de operaciones que elige el optimizador.",
   [("Acceso: full table scan o por índice (range, unique)", "Métodos de acceso: recorrido completo de la tabla, full table scan, o acceso por índice: range scan o unique scan."),
    ("Nested loops: tabla pequeña + índice en la otra", "Métodos de reunión: bucles anidados, nested loops, adecuados cuando una tabla es pequeña y la otra tiene índice;"),
    ("Hash join: conjuntos grandes sin índice · sort merge join", "hash join, para reunir grandes conjuntos sin índices adecuados; y la reunión por mezcla, sort merge join."),
    ("EXPLAIN PLAN · DBMS_XPLAN · SHOWPLAN · EXPLAIN ANALYZE", "Se obtiene con EXPLAIN PLAN y DBMS_XPLAN en Oracle, el plan gráfico o SHOWPLAN en SQL Server, y EXPLAIN y EXPLAIN ANALYZE, con tiempos reales, en PostgreSQL y MySQL.")])

sc(P2, "3.2 Ajuste (tuning)", "Buenas prácticas en SQL",
   "Buenas prácticas al escribir SQL.",
   [("Solo las columnas necesarias (no SELECT *) · filtrar pronto", "Seleccionar solo las columnas necesarias, nada de SELECT asterisco, y filtrar lo antes posible."),
    ("Sin funciones sobre columnas indexadas · LIKE '%x' no usa índice", "Evitar funciones sobre columnas indexadas en el WHERE, que impiden usar el índice salvo con índices basados en funciones, y ojo con LIKE con comodín al principio, que no usa el índice B-tree."),
    ("Variables de enlace: reutilizan planes y evitan inyección SQL", "Usar variables de enlace o parámetros en lugar de literales: el SGBD reutiliza los planes, evita los análisis duros, hard parses, y de paso se evita la inyección SQL."),
    ("Evitar N+1 de los ORM · operar por conjuntos", "Evitar el problema N más uno de los ORM, muchas consultas pequeñas en un bucle, y trabajar por conjuntos en vez de fila a fila con cursores."),
    ("Transacciones cortas · paginar · EXISTS en vez de subconsultas costosas", "Y transacciones cortas para reducir bloqueos, paginación de resultados, y EXISTS o reuniones en lugar de subconsultas correlacionadas costosas.")])

sc(P2, "3.2 Ajuste (tuning)", "Estadísticas e índices",
   "El optimizador basado en costes necesita estadísticas actualizadas.",
   [("Estadísticas: filas, valores distintos, histogramas", "Estadísticas sobre número de filas, valores distintos, distribución con histogramas y tamaño de índices."),
    ("DBMS_STATS · UPDATE STATISTICS · ANALYZE", "Se recogen automáticamente o con DBMS_STATS en Oracle, UPDATE STATISTICS en SQL Server y ANALYZE en PostgreSQL y MySQL. Las estadísticas obsoletas son causa frecuente de planes malos."),
    ("Hints · baselines de planes · perfiles SQL", "Para estabilizar planes: sugerencias o hints, con prudencia, líneas base de planes y perfiles SQL, o forzar planes con el Query Store."),
    ("Índices en búsquedas, reuniones (claves ajenas) y orden", "Índices en las columnas de búsqueda, de reunión, sobre todo las claves ajenas, y de ordenación, con buena selectividad: compuestos, de cobertura, basados en funciones, filtrados, bitmap o columnstore."),
    ("Sin índices redundantes · REBUILD / REORGANIZE", "Y evitar índices innecesarios, que penalizan las escrituras, y mantenerlos: reconstruir o reorganizar los fragmentados, con ALTER INDEX REBUILD o REORGANIZE en SQL Server.")])

sc(P2, "3.2 Ajuste (tuning)", "Memoria, E/S, concurrencia y mantenimiento",
   "Más áreas de ajuste.",
   [("Memoria: buffer cache / shared_buffers · PGA / work_mem · huge pages", "Memoria: dimensionar la caché de datos, buffer cache o shared_buffers, la memoria para ordenaciones, PGA o work_mem, y la caché de planes. Evitar el intercambio del sistema operativo, por ejemplo con huge pages para la SGA."),
    ("E/S: redo en disco rápido y separado · RAID 10 · SSD/NVMe", "Entrada y salida: el registro de transacciones, de escritura secuencial, en almacenamiento rápido y separado; SSD o NVMe; y RAID diez para bases transaccionales con muchas escrituras."),
    ("Particionamiento: rango, lista, hash → partition pruning", "Particionamiento de tablas grandes por rango de fechas, lista o hash: las consultas descartan particiones, partition pruning, y facilita el archivado."),
    ("Concurrencia: transacciones cortas · índices en FK · PgBouncer", "Concurrencia: reducir la contención por bloqueos con transacciones cortas e índices en las claves ajenas, analizar interbloqueos y agrupar conexiones con PgBouncer."),
    ("Mantenimiento: estadísticas, índices, DBCC CHECKDB, VACUUM", "Y mantenimiento periódico: estadísticas, índices, comprobar la integridad con DBCC CHECKDB o RMAN VALIDATE, VACUUM en PostgreSQL y purga de históricos. En SQL Server son muy usados los scripts de Ola Hallengren.")])

sc(P2, "4.1 Fallos y conceptos", "Tipos de fallos",
   "Pasamos a las copias de seguridad. Primero, los tipos de fallos.",
   [("Errores de sentencia · fallo de proceso de usuario", "Errores de sentencias, como de permisos o restricciones, y fallos de procesos de usuario, como una desconexión anómala."),
    ("Errores de usuario: la causa más frecuente de pérdida", "Errores de los usuarios: un borrado o actualización por error. Es la causa más frecuente de pérdida de datos."),
    ("Fallo de instancia: caída sin daño en los ficheros", "Fallo de la instancia: caída del servidor o del SGBD, sin daño en los ficheros."),
    ("Fallo de soporte (media failure) · corrupción de bloques", "Fallo de los soportes o media failure: pérdida o corrupción de ficheros por el fallo de un disco. Y corrupción de bloques."),
    ("Desastre (todo el CPD) · ransomware", "Y desastres, como la pérdida del centro de datos completo, y ataques como el ransomware, que además intenta destruir las copias.")])

sc(P2, "4.1 Fallos y conceptos", "RPO, RTO y recuperación",
   "Dos objetivos guían toda la estrategia.",
   [("RPO: máxima pérdida de datos aceptable (en tiempo)", "El erre pe o, objetivo de punto de recuperación, es la máxima pérdida de datos aceptable, medida en tiempo. Un erre pe o de quince minutos exige copiar el registro o replicar con esa frecuencia."),
    ("RTO: tiempo máximo para restablecer el servicio", "El erre te o, objetivo de tiempo de recuperación, es el tiempo máximo aceptable para restablecer el servicio."),
    ("Recuperación de instancia: REDO (roll forward) + UNDO (roll back)", "La recuperación de la instancia es automática al reiniciar: con los registros de transacciones rehace, roll forward, los cambios confirmados no escritos, y deshace, roll back, los no confirmados."),
    ("Recuperación de soportes: restaurar + aplicar logs", "La recuperación de soportes restaura los ficheros desde una copia y aplica después los registros generados desde entonces."),
    ("Completa o hasta un momento (PITR) · requiere ARCHIVELOG", "Puede ser completa, hasta el momento del fallo, o incompleta, hasta un momento elegido, pe i te erre, por ejemplo justo antes de un borrado erróneo. Requiere archivar los registros: ARCHIVELOG en Oracle, modelo completo en SQL Server, archivado del WAL en PostgreSQL o registro binario en MySQL.")])

sc(P2, "4.2 Tipos de copias", "Copias físicas y lógicas",
   "La primera clasificación: físicas o lógicas.",
   [("Físicas: ficheros a nivel de bloque, rápidas, permiten PITR", "Las físicas copian los ficheros de la base a nivel de bloque. Son rápidas, adecuadas para bases grandes y permiten la recuperación completa y a un momento determinado, junto con los registros."),
    ("RMAN · BACKUP DATABASE · pg_basebackup · XtraBackup", "Herramientas físicas: erre man, BACKUP DATABASE en SQL Server, pg_basebackup, pgBackRest o Barman, y Percona XtraBackup."),
    ("Lógicas: exportan datos y definiciones (Data Pump, pg_dump, mysqldump)", "Las lógicas, o exportaciones, extraen los datos y las definiciones de los objetos: Data Pump, con expdp e impdp, pg_dump y mysqldump."),
    ("Lógicas: portables, objetos sueltos · lentas, sin PITR", "Ventajas de las lógicas: son portables entre versiones y plataformas y permiten recuperar objetos concretos. Inconvenientes: lentas en bases grandes y no permiten recuperar a un momento determinado."),
    ("Las lógicas complementan, no sustituyen, a las físicas", "Por eso las lógicas complementan a las físicas, pero no las sustituyen.")])

sc(P2, "4.2 Tipos de copias", "En caliente y en frío",
   "La segunda clasificación: con la base parada o en marcha.",
   [("En frío (offline): base parada, ficheros consistentes", "En frío, offline o consistente: con la base parada limpiamente. Los ficheros son consistentes y es sencillo, pero interrumpe el servicio."),
    ("En caliente (online): base abierta, ficheros inconsistentes", "En caliente, online o inconsistente: con la base abierta y funcionando. Los ficheros pueden ser inconsistentes, porque cambian durante la copia."),
    ("En caliente: aplicar los logs · lo habitual en 24×7", "Por eso hay que aplicar los registros generados durante la copia, lo que exige el modo de archivado. Es lo habitual en producción veinticuatro por siete.")])

sc(P2, "4.2 Tipos de copias", "Completa, incremental y diferencial",
   "La tercera clasificación, por el alcance, es la más preguntada.",
   [("Completa: todo · base de cualquier estrategia", "Completa: copia todos los datos. Es la base de cualquier estrategia, pero ocupa más espacio y tiempo."),
    ("Incremental: cambios desde la última copia (de cualquier tipo)", "Incremental: copia solo lo que ha cambiado desde la última copia, completa o incremental. Es la más rápida y la que menos ocupa, pero restaurar exige la última completa y todas las incrementales posteriores, en orden."),
    ("Diferencial: cambios desde la última completa", "Diferencial: copia lo cambiado desde la última completa. Crece cada día, pero para restaurar basta la última completa y la última diferencial."),
    ("RMAN: nivel 0 (base) y nivel 1 (diferencial o acumulativa)", "En erre man hay incrementales de nivel cero, equivalente a una completa, y de nivel uno, que puede ser diferencial, desde la última de nivel uno o cero, el comportamiento por defecto, o acumulativa, desde la última de nivel cero. El block change tracking las acelera."),
    ("Copia del log: cada pocos minutos → PITR y menor RPO", "Y la copia del registro de transacciones, cada pocos minutos, que permite recuperar a un momento determinado y reducir el erre pe o. En SQL Server además trunca el registro.")])

sc(P2, "4.2 Tipos de copias", "Una estrategia típica",
   "Un ejemplo de estrategia completa.",
   [("Completa semanal (domingo)", "Una copia completa semanal, por ejemplo el domingo."),
    ("Incremental o diferencial diaria", "Incrementales o diferenciales diarias."),
    ("Log cada pocos minutos", "Copias del registro de transacciones cada pocos minutos."),
    ("Retención · exportaciones lógicas · copia fuera de las instalaciones", "Con un periodo de retención definido, exportaciones lógicas periódicas de los objetos críticos y copias fuera de las instalaciones."),
    ("Copia completa sintética: anterior + incrementales", "Variante: la copia completa sintética, que se construye combinando la completa anterior con las incrementales, sin volver a leer el origen.")])

sc(P2, "4.3 Herramientas", "Oracle RMAN y Flashback",
   "Oracle Recovery Manager, erre man, es la herramienta integrada de copia y recuperación.",
   [("En caliente, por bloque, comprimidas y cifradas · validación", "Hace copias en caliente, completas e incrementales a nivel de bloque, comprimidas y cifradas, y valida la integridad de los bloques."),
    ("Retención: por redundancia o ventana de recuperación", "La política de retención puede ser por redundancia, número de copias, o por ventana de recuperación, número de días recuperables. Registra las copias en el fichero de control o en un catálogo de recuperación."),
    ("FRA (Fast Recovery Area) · SBT a cintas · DUPLICATE", "Usa el área de recuperación rápida, FRA, para copias y registros archivados; se integra con cintas y software de copias mediante SBT; y duplica bases, por ejemplo para pruebas o bases en espera."),
    ("BACKUP · RESTORE · RECOVER · LIST · DELETE OBSOLETE · CROSSCHECK", "Comandos: BACKUP DATABASE PLUS ARCHIVELOG, RESTORE DATABASE, RECOVER DATABASE, LIST BACKUP, REPORT y DELETE OBSOLETE, y CROSSCHECK."),
    ("Flashback: Query, Table, Drop (papelera), Database", "Y las tecnologías Flashback recuperan errores lógicos sin restaurar copias: Flashback Query consulta datos de un momento pasado; Flashback Table devuelve una tabla al pasado; Flashback Drop recupera una tabla borrada de la papelera; y Flashback Database devuelve toda la base.")])

sc(P2, "4.3 Herramientas", "Copias en SQL Server, PostgreSQL y MySQL",
   "Las herramientas del resto de SGBD.",
   [("BACKUP: DIFFERENTIAL · COPY_ONLY · COMPRESSION · CHECKSUM", "En SQL Server, BACKUP DATABASE y BACKUP LOG, con opciones como DIFFERENTIAL, COPY_ONLY, que no altera la secuencia de copias, COMPRESSION, ENCRYPTION y CHECKSUM."),
    ("RESTORE: NORECOVERY · RECOVERY · STOPAT · VERIFYONLY", "Y RESTORE, con NORECOVERY para seguir aplicando copias, RECOVERY para dejar la base operativa, STOPAT para recuperar a un momento, y VERIFYONLY para verificar una copia sin restaurarla."),
    ("PostgreSQL: pg_basebackup + archivado WAL → recovery_target_time", "En PostgreSQL, pg_basebackup más el archivado continuo del WAL para la recuperación a un momento, configurando recovery_target_time. Y pgBackRest y Barman para copias avanzadas."),
    ("MySQL: mysqldump · XtraBackup · binlog con mysqlbinlog", "En MySQL, mysqldump para copias lógicas, Percona XtraBackup para físicas en caliente, y el registro binario con mysqlbinlog para la recuperación a un momento."),
    ("Corporativo: Veeam, Commvault, NetBackup, Storage Protect", "Y software corporativo con agentes para bases de datos: Veeam, Commvault, NetBackup, IBM Storage Protect, Dell, Bacula, Rubrik o Cohesity.")])

sc(P2, "4.4 Buenas prácticas", "Buenas prácticas de copias",
   "Las buenas prácticas de copias de seguridad.",
   [("Política según RPO, RTO, volumen, criticidad y retención legal", "Definir la política según el erre pe o, el erre te o, el volumen, la criticidad y los requisitos legales de retención."),
    ("Regla 3-2-1 · 3-2-1-1-0 (inmutable, 0 errores)", "La regla tres dos uno: tres copias, en dos soportes distintos, y una fuera de las instalaciones. Y la variante tres dos uno uno cero: además una copia inmutable o desconectada frente al ransomware, y cero errores en las pruebas de restauración."),
    ("Probar la restauración (mide el RTO real)", "Verificar las copias y, sobre todo, probar periódicamente la restauración: una copia no probada no garantiza nada, y el simulacro mide el erre te o real."),
    ("Cifrar copias y guardar las claves (certificado TDE, wallet)", "Cifrar las copias y proteger las claves, porque sin ellas no se restaura; y copiar también configuración, ficheros de control, certificados de TDE o la cartera de Oracle."),
    ("ENS mp.info.6: copias con las mismas garantías", "El ENS, en la medida eme pe punto info punto seis, exige copias que permitan recuperar los datos, con las mismas garantías de seguridad que los originales.")])

sc(P2, "5. Alta disponibilidad", "HA y recuperación ante desastres",
   "La alta disponibilidad mantiene el servicio con mínima interrupción ante fallos de componentes, mediante redundancia y conmutación por error. La recuperación ante desastres restaura el servicio en un centro alternativo.",
   [("Clúster activo-pasivo: almacenamiento compartido, reinicio en otro nodo", "Clúster de conmutación por error, activo pasivo: los nodos comparten el almacenamiento, y si el nodo activo falla, el clúster arranca la instancia en otro. Ejemplos: SQL Server FCI sobre WSFC, Oracle Clusterware o Pacemaker."),
    ("Ojo: el almacenamiento compartido es punto único de fallo", "Su punto débil es el almacenamiento compartido, que es un punto único de fallo salvo que se replique."),
    ("Oracle RAC: activo-activo, Cache Fusion, escalabilidad", "Oracle RAC es activo activo: varias instancias acceden a la vez a la misma base en almacenamiento compartido, coordinadas por Cache Fusion. Da alta disponibilidad y escalabilidad, pero es complejo y caro."),
    ("Replicación a una base en espera (standby)", "La replicación envía los cambios de la base primaria a bases secundarias o en espera, incluso en otro centro, que pueden tomar el relevo.")])

sc(P2, "5. Alta disponibilidad", "Replicación síncrona y asíncrona",
   "La replicación tiene dos modos, y la diferencia es clave.",
   [("Síncrona: confirma tras escribir en la secundaria → RPO 0", "Síncrona: la transacción no se confirma en la primaria hasta que se escribe en la secundaria. Pérdida de datos cero, erre pe o cero, pero con más latencia, para distancias cortas."),
    ("Asíncrona: confirma sin esperar → más rendimiento, RPO > 0", "Asíncrona: la primaria confirma sin esperar. Mejor rendimiento y apta para largas distancias, pero puede perder las últimas transacciones."),
    ("Data Guard: máxima protección / disponibilidad / rendimiento", "Oracle Data Guard: bases en espera físicas, réplica bloque a bloque, o lógicas; modos de máxima protección, máxima disponibilidad y máximo rendimiento; el Broker y el observador para la conmutación automática, Fast-Start Failover; y Active Data Guard para leer en la espera."),
    ("Always On AG: secundarias legibles · listener · log shipping", "SQL Server Always On Availability Groups: réplicas síncronas o asíncronas, conmutación automática, secundarias legibles y listener. Y el trasvase de registros, log shipping: sencillo, asíncrono y con conmutación manual."),
    ("PostgreSQL streaming + Patroni · MySQL InnoDB Cluster · Galera", "PostgreSQL: replicación en streaming, con hot standby de solo lectura y Patroni para la conmutación. MySQL: asíncrona y semisíncrona con GTID, e InnoDB Cluster con Group Replication. Galera: síncrona multimaestro. Y conjuntos de réplicas en MongoDB.")])

sc(P2, "5. Alta disponibilidad", "Conmutación y cerebro dividido",
   "Completamos la alta disponibilidad.",
   [("Replicación lógica: GoldenGate, PostgreSQL lógica, Debezium", "La replicación lógica entre bases, incluso heterogéneas, con GoldenGate, la replicación transaccional de SQL Server, la lógica de PostgreSQL o Debezium, sirve para migraciones con poca parada."),
    ("Switchover: planificado, sin pérdida", "Switchover es el cambio planificado de papeles entre primaria y secundaria, sin pérdida de datos, por ejemplo para mantenimiento."),
    ("Failover: no planificado, puede perder datos si es asíncrona", "Failover es el cambio no planificado ante un fallo, que puede perder datos si la replicación es asíncrona."),
    ("Split brain → quórum, testigo, fencing (STONITH)", "El riesgo es el cerebro dividido, split brain: dos nodos creen ser primarios y aceptan escrituras. Se evita con quórum, testigos y aislamiento del nodo fallido, fencing o STONITH."),
    ("Diseño según RTO/RPO · pruebas · ENS op.cont", "Se diseña según el erre te o y el erre pe o, el coste y la complejidad, con pruebas periódicas, integrado en el plan de continuidad y en las medidas op punto cont del ENS.")])

sc(P2, "6. Seguridad", "Amenazas y autenticación",
   "Pasamos a la seguridad de las bases de datos.",
   [("Amenazas: accesos internos, inyección SQL, fuga, privilegios", "Amenazas: accesos no autorizados, también internos y de privilegiados, inyección SQL, fuga de datos, privilegios excesivos, vulnerabilidades sin parchear, configuraciones inseguras, ransomware y entornos de prueba con datos reales."),
    ("Contraseñas robustas · fuera cuentas por defecto", "Autenticación: contraseñas robustas con políticas o perfiles, eliminar o bloquear cuentas por defecto y cambiar sus contraseñas."),
    ("Integrada con Kerberos/AD, LDAP, Entra ID · MFA", "Autenticación integrada con el directorio, Kerberos y Active Directory, LDAP o Entra ID, y doble factor para el acceso administrativo."),
    ("Cuentas nominales para administradores", "Y cuentas nominales, no compartidas, para los administradores.")])

sc(P2, "6. Seguridad", "Autorización y cifrado",
   "Autorización y cifrado.",
   [("Mínimo privilegio: las apps nunca con SYS, sa, postgres o root", "Mínimo privilegio y separación de funciones: nunca usar SYS, SYSTEM, sa, postgres o root para aplicaciones ni para el día a día. Roles para asignar privilegios y revisión periódica."),
    ("Seguridad por fila: VPD, Row-Level Security · Database Vault", "Seguridad a nivel de fila y de columna: Virtual Private Database en Oracle, Row Level Security en SQL Server y PostgreSQL. Oracle Database Vault impide incluso al de be a ver los datos de las aplicaciones. Y PAM para el acceso privilegiado."),
    ("TDE: cifrado transparente en reposo · claves en HSM/KMS", "Cifrado en reposo con TDE, Transparent Data Encryption: cifra los ficheros y las copias sin tocar las aplicaciones, con las claves en una cartera, un HSM o un gestor de claves."),
    ("Always Encrypted: el SGBD nunca ve el dato en claro", "Cifrado de columnas y Always Encrypted de SQL Server, donde el propio SGBD nunca ve los datos en claro."),
    ("TLS en tránsito · cifrado de copias", "Y TLS para los datos en tránsito, y cifrado de las copias de seguridad.")])

sc(P2, "6. Seguridad", "Enmascaramiento, auditoría y bastionado",
   "Más medidas de seguridad.",
   [("Enmascaramiento estático (pruebas) y dinámico (consulta)", "Enmascaramiento estático, para las copias en entornos de desarrollo y pruebas, y dinámico, que oculta datos en tiempo de consulta: Dynamic Data Masking o Data Redaction. Y anonimización y seudonimización."),
    ("Auditoría: Unified Auditing, SQL Server Audit, pgAudit → SIEM", "Auditoría de accesos y operaciones, protegiendo los registros y enviándolos a un SIEM: Unified Auditing de Oracle, SQL Server Audit, pgAudit. Y herramientas DAM, de monitorización de actividad, como Guardium o Imperva."),
    ("Parches: Oracle trimestral (CPU/RU) · Microsoft mensual", "Bastionado: aplicar parches. Oracle publica sus actualizaciones críticas trimestralmente, y Microsoft mensualmente. Mantener versiones con soporte."),
    ("Nunca expuesta a Internet · pg_hba.conf · xp_cmdshell off", "Instalación mínima, deshabilitar funciones peligrosas como xp_cmdshell, y restringir la red: una base nunca debe exponerse a Internet; solo los servidores de aplicaciones autorizados, con cortafuegos, pg_hba punto conf o el listener."),
    ("Guías CCN-STIC, CIS · DBSAT · consultas parametrizadas", "Guías CCN-STIC y CIS Benchmarks, herramientas como Oracle DBSAT o SQL Vulnerability Assessment, y frente a la inyección SQL, consultas parametrizadas y cuentas de aplicación con mínimos privilegios.")])

sc(P2, "6. Seguridad", "Marco normativo",
   "Las bases de datos suelen contener datos personales, así que aplican el RGPD, la LOPDGDD y el ENS.",
   [("RGPD art. 32: cifrado, seudonimización, resiliencia, restaurar", "El artículo treinta y dos del RGPD: seudonimización y cifrado, confidencialidad, integridad, disponibilidad y resiliencia, capacidad de restaurar y verificación periódica de las medidas."),
    ("Minimización, conservación limitada, privacidad desde el diseño", "Además: minimización, limitación del plazo de conservación, protección desde el diseño y por defecto, y registro de actividades de tratamiento."),
    ("Brechas a la AEPD en 72 horas", "Y notificación de las violaciones de seguridad a la AEPD en setenta y dos horas."),
    ("ENS: op.acc · op.exp.8 · mp.info · mp.info.6 · op.exp.2 · op.exp.4", "En el ENS: control de acceso op punto acc, registro de actividad op exp ocho, protección de la información eme pe punto info, copias eme pe info seis, configuración op exp dos y actualizaciones op exp cuatro.")])

sc(P2, "7. Otras tareas", "Migraciones, entornos y licencias",
   "Por último, otras tareas de administración.",
   [("Upgrade: AutoUpgrade, pg_upgrade · probar · marcha atrás", "Actualizar la versión del SGBD con las herramientas del fabricante, como Oracle AutoUpgrade o pg_upgrade, probando antes la compatibilidad y el rendimiento, y con plan de marcha atrás."),
    ("De Oracle a PostgreSQL: ora2pg, PL/SQL → PL/pgSQL", "Migraciones entre SGBD, por ejemplo de Oracle a PostgreSQL, cada vez más frecuente en la Administración para ahorrar licencias: hay que convertir esquema, código de pe ele ese cu ele a PL pg SQL, y datos, con herramientas como ora2pg."),
    ("Entornos con datos enmascarados · consolidación (PDB) · IaC", "Gestión de entornos: refrescar desarrollo y pruebas con datos enmascarados, consolidar bases, por ejemplo con las PDB, y automatizar con infraestructura como código u operadores de Kubernetes."),
    ("Ciclo de vida del dato: archivado y purga (ILM)", "Ciclo de vida del dato: archivar históricos, purgar según la retención, y gestión del ciclo de vida de la información."),
    ("Licencias: por núcleo (factor Oracle), CAL, opciones de pago", "Y licencias: los SGBD comerciales se licencian por procesador o núcleo, con el factor de núcleos de Oracle, por usuario o por servidor más CAL en SQL Server, con opciones de pago y efectos de la virtualización. Las auditorías del fabricante pueden salir caras.")])

sc(P2, "8. Detalles de examen", "Detalles que suelen preguntarse",
   "Unos detalles concretos que aparecen en las preguntas.",
   [("BLOB (dentro de la BD) vs BFILE (puntero a fichero externo)", "En Oracle, el BLOB guarda datos binarios dentro de la base, con transacciones y copias; el BFILE es un puntero a un fichero externo, de solo lectura y fuera de las transacciones."),
    ("HA: AlwaysOn · RAC y Data Guard · Patroni · InnoDB Cluster", "Alta disponibilidad por producto: AlwaysOn en SQL Server, RAC y Data Guard en Oracle, streaming con Patroni en PostgreSQL, e InnoDB Cluster en MySQL."),
    ("SGBD orientados a objetos: Versant, ObjectStore, db4o", "SGBD orientados a objetos: Versant, ObjectStore, db4o, ObjectDB y GemStone.")])

sc(P2, "Repaso final", "Lo que no puede fallarte en el examen",
   "Terminamos con lo imprescindible.",
   [("AWR (instantáneas) · ADDM (diagnóstico) · ASH · pg_stat_statements", "Monitorización: AWR guarda instantáneas, ADDM diagnostica, ASH muestrea sesiones, y pg_stat_statements en PostgreSQL."),
    ("Incremental (desde la última) vs diferencial (desde la completa)", "Copias: la incremental copia desde la última copia; la diferencial, desde la última completa."),
    ("RPO = datos perdidos · RTO = tiempo de parada", "El erre pe o mide los datos que se pueden perder; el erre te o, el tiempo de parada."),
    ("Síncrona = RPO 0 · asíncrona = más rendimiento", "La replicación síncrona da erre pe o cero; la asíncrona, más rendimiento con posible pérdida."),
    ("TDE en reposo · TLS en tránsito · enmascarar pruebas", "Y seguridad: TDE en reposo, TLS en tránsito, mínimo privilegio y datos enmascarados en pruebas. Mucho ánimo.")])

PARTS = {1: P1, 2: P2}

# pronunciación: solo en la narración
import re as _re
_PH = {'ADDM': 'a de de eme', 'AWR': 'a uve doble erre', 'ASH': 'a ese hache', 'ASM': 'a ese eme', 'ASSM': 'a ese ese eme',
       'ODBC': 'o de be ce', 'OLTP': 'o ele te pe', 'ETL': 'e te ele', 'IBM': 'i be eme', 'LOPDGDD': 'ele o pe de ge de de',
       'AEPD': 'a e pe de', 'UTF': 'u te efe', 'CI CD': 'ce i ce de', 'SGA': 'ese ge a', 'IOPS': 'i ops', 'DAM': 'de a eme',
       'PAM': 'pe a eme', 'GTID': 'ge te i de', 'JSONB': 'yeison be', 'FRA': 'efe erre a', 'SRE': 'ese erre e', 'ORM': 'o erre eme',
       'ENS': 'e ene ese', 'HSM': 'hache ese eme', 'SIEM': 'siem', 'VACUUM': 'vácum', 'SMON': 'ese mon', 'PMON': 'pe mon',
       'MMON': 'eme mon', 'BFILE': 'be fail', 'BLOB': 'blob', 'GiST': 'gist', 'BRIN': 'brin', 'GIN': 'gin', 'CKPT': 'ce ka pe te',
       'TLS': 'te ele ese', 'MySQL': 'mai ese cu ele', 'MyISAM': 'mai isam', 'NOMOUNT': 'no maunt', 'MOUNT': 'maunt',
       'SPFILE': 'ese pe fail', 'SQLite': 'ese cu ele lait', 'RDS': 'erre de ese', 'CAL': 'cal', 'ARC': 'arc'}
def _ph(t):
    for k, v in _PH.items(): t = _re.sub(r'(?<![\w/])' + _re.escape(k) + r'(?![\w/])', v, t)
    return t
for _P in PARTS.values():
    for _s in _P:
        _s['intro'] = _ph(_s['intro']); _s['items'] = [(a, _ph(b)) for a, b in _s['items']]
