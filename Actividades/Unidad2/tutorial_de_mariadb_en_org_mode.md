#+TITLE: Tutorial Práctico de MariaDB: Instalación, Usuarios, Bases de Datos y Tablas
#+SUBTITLE: Curso de Minería de Datos — Entorno Debian 13 y Emacs Org-mode
#+AUTHOR: Material de Curso
#+LANGUAGE: es
#+OPTIONS: toc:2 num:t ^:nil
#+LATEX_CLASS: article
#+LATEX_CLASS_OPTIONS: [11pt,letterpaper]
#+LATEX_HEADER: \usepackage[utf8]{inputenc}
#+LATEX_HEADER: \usepackage[T1]{fontenc}
#+LATEX_HEADER: \usepackage[spanish]{babel}
#+LATEX_HEADER: \usepackage{geometry}
#+LATEX_HEADER: \geometry{margin=2.5cm}
#+LATEX_HEADER: \usepackage{xcolor}
#+LATEX_HEADER: \usepackage{listings}
#+LATEX_HEADER: \lstset{basicstyle=\ttfamily\small, breaklines=true, frame=single, backgroundcolor=\color{gray!10}}

* Introducción

Este documento presenta una guía paso a paso para instalar y configurar el sistema gestor de bases de datos relacionales *MariaDB* en *Debian 13*, así como las operaciones fundamentales para crear usuarios con privilegios controlados, bases de datos y tablas relacionales orientadas a prácticas de Minería de Datos.

* 1. Instalación de MariaDB en Debian 13

En Debian 13, MariaDB es el motor relacional compatible con MySQL disponible de manera nativa en los repositorios oficiales.

** 1.1. Actualización e instalación de paquetes

Abre una terminal del sistema y actualiza los índices de paquetes antes de instalar el servidor y el cliente de línea de comandos:

#+begin_src bash :eval no
sudo apt update
sudo apt install mariadb-server mariadb-client
#+end_src

** 1.2. Verificación del servicio

Comprueba que el demonio de MariaDB esté activo y verifica la versión instalada:

#+begin_src bash :eval no
sudo systemctl status mariadb
sudo mariadb --version
#+end_src

** 1.3. Configuración inicial de seguridad (Opcional)

Se recomienda ejecutar el asistente de seguridad inicial para ajustar políticas de acceso, eliminar bases de datos de prueba y deshabilitar accesos remotos innecesarios:

#+begin_src bash :eval no
sudo mariadb-secure-installation
#+end_src

* 2. Conexión al servidor MariaDB

En instalaciones de Debian, la cuenta administrativa =root= utiliza por defecto autenticación mediante /unix socket/ cuando se invoca con =sudo=:

#+begin_src bash :eval no
sudo mariadb
#+end_src

Al ingresar correctamente, el cliente mostrará el indicador interactivo:

#+begin_example
MariaDB [(none)]>
#+end_example

Para salir de la consola interactiva en cualquier momento, ejecuta =EXIT;= o =QUIT;=.

* 3. Creación de una base de datos

Para las prácticas del curso, crea una base de datos dedicada (por ejemplo, =mineria_datos=) configurada con codificación =utf8mb4= para garantizar el soporte completo de acentos, caracteres especiales y símbolos:

#+begin_src sql :eval no
CREATE DATABASE IF NOT EXISTS mineria_datos
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

-- Verificar que la base de datos fue creada
SHOW DATABASES;
#+end_src

* 4. Creación de usuarios y asignación de permisos

Por seguridad y buenas prácticas, no se debe utilizar la cuenta =root= para ejecutar scripts o bloques de código cotidianos. En su lugar, crea un usuario específico con privilegios restringidos únicamente a la base de datos del curso:

#+begin_src sql :eval no
-- Crear usuario para conexiones locales
CREATE USER IF NOT EXISTS 'alumno_md'@'localhost'
  IDENTIFIED BY 'ClaveSegura2026!';

-- Otorgar todos los privilegios únicamente sobre mineria_datos
GRANT ALL PRIVILEGES ON mineria_datos.* TO 'alumno_md'@'localhost';

-- Recargar la tabla de privilegios
FLUSH PRIVILEGES;
#+end_src

Para comprobar el acceso con el nuevo usuario desde la terminal del sistema:

#+begin_src bash :eval no
mariadb -u alumno_md -p mineria_datos
#+end_src

* 5. Creación de tablas y manipulación de datos

** 5.1. Definición de esquema (DDL)

Selecciona la base de datos activa con =USE= y define las tablas necesarias. A modo de ejemplo para prácticas de análisis y sistemas de recomendación, crearemos las tablas =usuarios= y =valoraciones= relacionadas mediante una llave foránea:

#+begin_src sql :eval no
USE mineria_datos;

CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL,
    edad INT,
    ciudad VARCHAR(100),
    fecha_registro DATE DEFAULT (CURRENT_DATE)
);

CREATE TABLE IF NOT EXISTS valoraciones (
    id_valoracion INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    item VARCHAR(120) NOT NULL,
    calificacion DECIMAL(3,1) NOT NULL,
    CONSTRAINT chk_calificacion CHECK (calificacion >= 0 AND calificacion <= 10),
    CONSTRAINT fk_valoracion_usuario FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario)
        ON DELETE CASCADE
);
#+end_src

Para inspeccionar las tablas creadas y verificar sus tipos de datos y restricciones:

#+begin_src sql :eval no
SHOW TABLES;
DESCRIBE usuarios;
DESCRIBE valoraciones;
#+end_src

** 5.2. Inserción y consulta de registros (DML)

Inserta algunos registros de prueba y realiza una consulta con =JOIN= para combinar información entre ambas tablas:

#+begin_src sql :eval no
INSERT INTO usuarios (nombre, edad, ciudad) VALUES
    ('Ana', 21, 'Saltillo'),
    ('Luis', 23, 'Monterrey'),
    ('Sofia', 20, 'Saltillo');

INSERT INTO valoraciones (id_usuario, item, calificacion) VALUES
    (1, 'Algoritmos y Estructuras', 9.5),
    (1, 'Algebra Lineal', 8.5),
    (2, 'Algoritmos y Estructuras', 7.0),
    (3, 'Algebra Lineal', 9.0);

SELECT u.nombre, u.ciudad, v.item, v.calificacion
FROM valoraciones v
JOIN usuarios u ON v.id_usuario = u.id_usuario
ORDER BY u.nombre, v.calificacion DESC;
#+end_src

* 6. Integración con Emacs Org-babel y Python 3

** 6.1. Ejecución directa desde bloques SQL en Org-mode

Una vez configurado =sql= en =org-babel-do-load-languages= dentro de =init.el=, puedes ejecutar consultas contra MariaDB indicando =:engine mysql= y los parámetros de conexión:

#+begin_example
,#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos
SELECT ciudad, COUNT(*) AS total_usuarios
FROM usuarios
GROUP BY ciudad;
,#+end_src
#+end_example

** 6.2. Lectura de tablas en Python 3 con pandas

Para analizar los datos en Python 3 mediante =pandas=, puedes instalar un conector compatible (=pymysql= o =mariadb=) y cargar cualquier consulta SQL directamente en un =DataFrame=:

#+begin_src python :eval no
import pymysql
import pandas as pd

conexion = pymysql.connect(
    host="localhost",
    user="alumno_md",
    password="ClaveSegura2026!",
    database="mineria_datos",
    charset="utf8mb4"
)

consulta = """
SELECT u.nombre, u.edad, u.ciudad, v.item, v.calificacion
FROM valoraciones v
JOIN usuarios u ON v.id_usuario = u.id_usuario;
"""

df = pd.read_sql(consulta, conexion)
conexion.close()

print(df)
#+end_src

* 7. Exportación de este documento desde Emacs

Para generar versiones distribuibles de este tutorial desde Emacs:

- *Exportar a archivo LaTeX (=.tex=):* presiona =C-c C-e l l=.
- *Compilar directamente a PDF (=.pdf=):* presiona =C-c C-e l p=.