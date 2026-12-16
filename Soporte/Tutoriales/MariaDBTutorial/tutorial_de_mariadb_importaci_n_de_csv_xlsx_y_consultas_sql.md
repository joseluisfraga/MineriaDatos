#+TITLE: Tutorial Básico de MariaDB: Importación de Archivos CSV/XLSX y Consultas SQL
#+AUTHOR: Curso de Minería de Datos
#+LANGUAGE: es
#+OPTIONS: toc:2 num:t
#+LATEX_CLASS: article
#+LATEX_CLASS_OPTIONS: [12pt]

#+LATEX_HEADER: \usepackage[letterpaper, left=3.17cm, right=3.17cm, top=2.54cm, bottom=2.54cm]{geometry}
#+LATEX_HEADER: \usepackage[T1]{fontenc}
#+LATEX_HEADER: \usepackage[spanish]{babel}
#+LATEX_HEADER: \usepackage{mathptmx}
#+LATEX_HEADER: \usepackage{amsmath,amsfonts,amssymb}
#+LATEX_HEADER: \usepackage{graphicx}
#+LATEX_HEADER: \usepackage{float}
#+LATEX_HEADER: \setlength{\parskip}{0.5em}

* Introducción y Preparación del Entorno

En proyectos reales de minería de datos, la información rara vez nace dentro de una base de datos relacional: normalmente llega en hojas de cálculo (=xlsx=) o archivos de texto delimitado (=csv=). Cargar estos archivos en *MariaDB* permite indexar registros, asegurar integridad referencial y ejecutar consultas analíticas eficientes antes de pasar los subconjuntos relevantes a *Python 3* o *R*.

** Creación de la base de datos y tablas de trabajo
Suponiendo que ya cuentas con *MariaDB* instalado y con un usuario de trabajo (por ejemplo, =alumno_md= o =joseluis=), crea una base de datos dedicada con codificación =utf8mb4= para conservar acentos y caracteres especiales:

#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -B
CREATE DATABASE IF NOT EXISTS mineria_datos
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE mineria_datos;

DROP TABLE IF EXISTS ventas;
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id_cliente INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    ciudad VARCHAR(80) NOT NULL,
    segmento VARCHAR(40) NOT NULL
);

CREATE TABLE ventas (
    id_venta INT PRIMARY KEY,
    id_cliente INT NOT NULL,
    producto VARCHAR(100) NOT NULL,
    categoria VARCHAR(60) NOT NULL,
    cantidad INT NOT NULL,
    precio_unitario DECIMAL(10,2) NOT NULL,
    fecha_venta DATE NOT NULL,
    CONSTRAINT fk_ventas_clientes FOREIGN KEY (id_cliente)
        REFERENCES clientes(id_cliente)
        ON DELETE CASCADE
);
#+end_src

* Importación de Archivos CSV a MariaDB

** Generación de archivos CSV de ejemplo
Para practicar de manera reproducible, generamos dos archivos =.csv= en =/tmp/= con información de clientes y ventas:

#+begin_src shell :results silent
cat << 'EOF' > /tmp/clientes.csv
id_cliente,nombre,ciudad,segmento
1,Ana García,Saltillo,Académico
2,Luis Pérez,Monterrey,Industria
3,Sofía Martínez,Saltillo,Académico
4,Carlos Ruiz,Torreón,Servicios
5,Elena Torres,Monterrey,Industria
EOF

cat << 'EOF' > /tmp/ventas.csv
id_venta,id_cliente,producto,categoria,cantidad,precio_unitario,fecha_venta
101,1,Sensor Térmico,Hardware,3,450.00,2026-01-15
102,2,Licencia Análisis,Software,1,2800.00,2026-01-18
103,1,Módulo WiFi,Hardware,5,180.00,2026-02-02
104,3,Libro Estadística,Bibliografía,2,620.00,2026-02-10
105,4,Servidor Local,Hardware,1,9500.00,2026-02-14
106,5,Licencia Análisis,Software,2,2800.00,2026-03-01
107,2,Sensor Térmico,Hardware,4,450.00,2026-03-05
EOF
#+end_src

** Método 1: Carga rápida con =LOAD DATA LOCAL INFILE=
La instrucción =LOAD DATA LOCAL INFILE= permite importar archivos =.csv= directamente desde el cliente de MariaDB a una tabla existente:

- =FIELDS TERMINATED BY ','=: indica el separador de columnas.
- =OPTIONALLY ENCLOSED BY '"'=: maneja textos entrecomillados que contengan comas internas.
- =LINES TERMINATED BY '\n'=: define el salto de línea (en archivos creados en Windows puede ser ='\r\n'=).
- =IGNORE 1 ROWS=: omite la fila de encabezados del archivo CSV.

#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos --local-infile=1 -B
LOAD DATA LOCAL INFILE '/tmp/clientes.csv'
INTO TABLE clientes
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(id_cliente, nombre, ciudad, segmento);

LOAD DATA LOCAL INFILE '/tmp/ventas.csv'
INTO TABLE ventas
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(id_venta, id_cliente, producto, categoria, cantidad, precio_unitario, fecha_venta);

SELECT COUNT(*) AS total_clientes FROM clientes;
SELECT COUNT(*) AS total_ventas FROM ventas;
#+end_src

*Nota sobre permisos de carga local:* Si el servidor de MariaDB tiene deshabilitada la carga local, puede activarse en la sesión administrativa con =SET GLOBAL local_infile = 1;= o utilizar el segundo método desde terminal con =mariadb-import=.

** Método 2: Herramienta de línea de comandos =mariadb-import=
También es posible importar desde la terminal del sistema usando =mariadb-import= (el nombre del archivo debe coincidir con el nombre de la tabla, por ejemplo =clientes.csv= $\rightarrow$ tabla =clientes=):

#+begin_src shell :eval no
mariadb-import --local \
  --fields-terminated-by=',' \
  --fields-optionally-enclosed-by='"' \
  --lines-terminated-by='\n' \
  --ignore-lines=1 \
  -u alumno_md -pClaveSegura2026! \
  mineria_datos /tmp/clientes.csv
#+end_src

* Importación de Archivos Excel (=xlsx=) a MariaDB

MariaDB no lee de forma nativa el formato binario comprimido =.xlsx=, ya que un libro de Excel puede contener múltiples hojas, fórmulas y formatos visuales. La estrategia estándar y reproducible consiste en usar *Python 3* (=pandas= junto con =openpyxl= y un conector como =pymysql= o =sqlalchemy=) para validar tipos de datos, limpiar encabezados y volcar cada hoja a una tabla de MariaDB.

** Instalación de dependencias en Python 3
En Debian 13 (dentro de tu entorno virtual o mediante paquetes del sistema):

#+begin_src shell :eval no
pip install pandas openpyxl pymysql sqlalchemy
#+end_src

** Creación de un libro =.xlsx= y carga hacia MariaDB
El siguiente bloque crea un libro de Excel con una hoja llamada =inventario= y lo importa automáticamente como una nueva tabla en MariaDB:

#+begin_src python :results output
import pandas as pd
from sqlalchemy import create_engine

# 1. Crear un archivo .xlsx de muestra
datos_excel = pd.DataFrame({
    "codigo": ["PRD-01", "PRD-02", "PRD-03", "PRD-04"],
    "producto": ["Sensor Térmico", "Módulo WiFi", "Servidor Local", "Licencia Análisis"],
    "existencia": [42, 85, 7, 150],
    "costo_almacen": [310.0, 110.0, 7200.0, 500.0]
})
ruta_xlsx = "/tmp/catalogo_productos.xlsx"
datos_excel.to_excel(ruta_xlsx, sheet_name="inventario", index=False)

# 2. Leer la hoja específica del archivo .xlsx
df = pd.read_excel(ruta_xlsx, sheet_name="inventario")
df.columns = [c.strip().lower() for c in df.columns]

# 3. Conectar con MariaDB y exportar la tabla
cadena_conexion = "mysql+pymysql://alumno_md:ClaveSegura2026!@localhost:3306/mineria_datos"
motor = create_engine(cadena_conexion)

df.to_sql(
    name="inventario_productos",
    con=motor,
    if_exists="replace",  # Opciones: 'fail', 'replace', 'append'
    index=False
)

print("Tabla 'inventario_productos' cargada correctamente desde Excel.")
print(df)
#+end_src

* Consultas Básicas y Exploración en SQL

Una vez pobladas las tablas, el lenguaje SQL permite inspeccionar, filtrar, ordenar y transformar los registros antes de modelarlos.

** Selección, alias y columnas calculadas
La cláusula =SELECT= proyecta columnas específicas y permite crear atributos derivados mediante expresiones aritméticas:

#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos -B
SELECT
    id_venta,
    producto,
    cantidad,
    precio_unitario,
    (cantidad * precio_unitario) AS subtotal
FROM ventas;
#+end_src

** Filtrado condicional (=WHERE=, =IN=, =BETWEEN=, =LIKE=)
Permite extraer subconjuntos que cumplan criterios lógicos o de rango:

#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos -B
-- Ventas de Hardware o Software ocurridas en febrero o marzo de 2026 con monto mayor a 1000
SELECT
    id_venta,
    producto,
    categoria,
    (cantidad * precio_unitario) AS subtotal,
    fecha_venta
FROM ventas
WHERE categoria IN ('Hardware', 'Software')
  AND fecha_venta BETWEEN '2026-02-01' AND '2026-03-31'
  AND (cantidad * precio_unitario) > 1000
ORDER BY subtotal DESC;
#+end_src

* Consultas Intermedias: Agregaciones, Uniones y Vistas

** Funciones de agregación y agrupamiento (=GROUP BY= y =HAVING=)
En minería de datos, resumir distribuciones por categoría es fundamental. Mientras =WHERE= filtra filas individuales antes de agrupar, =HAVING= filtra grupos ya resumidos:

#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos -B
SELECT
    categoria,
    COUNT(*) AS num_operaciones,
    SUM(cantidad) AS unidades_vendidas,
    ROUND(AVG(cantidad * precio_unitario), 2) AS ticket_promedio,
    SUM(cantidad * precio_unitario) AS ingreso_total
FROM ventas
GROUP BY categoria
HAVING ingreso_total >= 2000
ORDER BY ingreso_total DESC;
#+end_src

** Combinación de tablas relacionales (=INNER JOIN= y =LEFT JOIN=)
Las tablas normalizadas se integran mediante claves primarias y foráneas:

- =INNER JOIN=: devuelve únicamente los registros que tienen coincidencia en ambas tablas.
- =LEFT JOIN=: conserva todos los registros de la tabla izquierda, rellenando con =NULL= cuando no hay coincidencia en la tabla derecha (útil para detectar clientes sin compras o productos sin inventario).

#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos -B
-- Resumen de gasto por cliente y ciudad usando INNER JOIN
SELECT
    c.nombre,
    c.ciudad,
    c.segmento,
    COUNT(v.id_venta) AS compras_realizadas,
    COALESCE(SUM(v.cantidad * v.precio_unitario), 0) AS gasto_total
FROM clientes c
LEFT JOIN ventas v ON c.id_cliente = v.id_cliente
GROUP BY c.id_cliente, c.nombre, c.ciudad, c.segmento
ORDER BY gasto_total DESC;
#+end_src

** Uso de expresiones de tabla comunes (=CTE= con =WITH=) y vistas (=VIEW=)
Para consultas analíticas complejas, una *CTE* (=WITH=) divide el cálculo en pasos legibles, y una *vista* (=CREATE VIEW=) guarda la consulta en el servidor como si fuera una tabla virtual reutilizable:

#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos -B
CREATE OR REPLACE VIEW vista_resumen_ventas AS
WITH ventas_detalladas AS (
    SELECT
        v.id_venta,
        c.nombre AS cliente,
        c.ciudad,
        v.producto,
        v.categoria,
        v.cantidad,
        (v.cantidad * v.precio_unitario) AS monto,
        i.existencia AS stock_actual
    FROM ventas v
    JOIN clientes c ON v.id_cliente = c.id_cliente
    LEFT JOIN inventario_productos i ON v.producto = i.producto
)
SELECT * FROM ventas_detalladas;

SELECT cliente, ciudad, producto, monto, stock_actual
FROM vista_resumen_ventas
ORDER BY monto DESC;
#+end_src

* Integración del Resultado en Python 3 dentro de Org-babel

Finalmente, cualquier consulta o vista creada en MariaDB puede pasarse directamente a un bloque de *Python 3* mediante =:var= para construir una matriz de diseño o calcular métricas estadísticas:

#+name: tabla_ciudad_categoria
#+begin_src sql :engine mysql :cmdline -u alumno_md -pClaveSegura2026! -D mineria_datos -B
SELECT ciudad, categoria, SUM(monto) AS total
FROM vista_resumen_ventas
GROUP BY ciudad, categoria
ORDER BY ciudad, categoria;
#+end_src

#+begin_src python :var datos=tabla_ciudad_categoria :results output
import pandas as pd

df_resumen = pd.DataFrame(datos, columns=["ciudad", "categoria", "total"])
df_resumen["total"] = df_resumen["total"].astype(float)

tabla_pivote = df_resumen.pivot_table(
    index="ciudad",
    columns="categoria",
    values="total",
    fill_value=0.0
)

print("Matriz de ingresos por ciudad y categoría:")
print(tabla_pivote)
#+end_src

* Ejercicios Propuestos

1. Crea un archivo =proveedores.csv= con al menos $4$ registros (=id_proveedor=, =empresa=, =pais=) e impórtalo en MariaDB utilizando =LOAD DATA LOCAL INFILE=.
2. Exporta una tabla de calificaciones de estudiantes desde un archivo =calificaciones.xlsx= hacia MariaDB usando *Python 3* (=pandas= y =sqlalchemy=), asegurándote de convertir los nombres de columnas a minúsculas y sin espacios.
3. Escribe una consulta SQL que calcule, por cada ciudad, el número de clientes distintos que han realizado compras, el monto mínimo, el monto máximo y el promedio de gasto por operación.