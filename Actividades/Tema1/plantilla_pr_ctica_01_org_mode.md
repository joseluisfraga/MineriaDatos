#+TITLE: Práctica 01: Flujo Reproducible SQL y Python en Org-mode
#+SUBTITLE: Curso de Minería de Datos — Licenciatura en Matemáticas
#+AUTHOR: [Nombre del Estudiante]
#+DATE: \today
#+OPTIONS: toc:nil num:t ^:nil
#+STARTUP: overview inlineimages
#+PROPERTY: header-args:sql :engine sqlite :db practica01.db :colnames yes
#+PROPERTY: header-args:python :results output :exports both

* Objetivo de la Práctica
Configurar y ejecutar un flujo de trabajo de programación literaria en *Emacs + Org-mode* que integre:
1. Definición de esquema y consulta de datos relacionales mediante *SQL* (SQLite).
2. Formalización matemática de métricas de distancia en espacios vectoriales usando $\LaTeX$.
3. Transferencia directa de tablas SQL hacia *Python 3* para cálculo matricial y visualización reproducible.

* Marco Matemático
Sea $X = \{ \mathbf{x}_1, \mathbf{x}_2, \dots, \mathbf{x}_n \} \subset \mathbb{R}^d$ un conjunto de $n$ observaciones descritas por $d$ atributos numéricos. La distancia de Minkowski de orden $p \ge 1$ entre dos vectores $\mathbf{x}_i, \mathbf{x}_j \in \mathbb{R}^d$ se define como:

$$d_p(\mathbf{x}_i, \mathbf{x}_j) = \left( \sum_{k=1}^{d} |x_{ik} - x_{jk}|^p \right)^{\frac{1}{p}}$$

En particular:
- Para $p = 1$, obtenemos la *distancia de Manhattan* ($L_1$).
- Para $p = 2$, obtenemos la *distancia Euclidiana* ($L_2$).

* Paso 1: Creación y Consulta en SQL
Ejecuta el siguiente bloque con =C-c C-c= para crear una base de datos de calificaciones de películas y extraer la matriz de preferencias.

#+NAME: crear_bd
#+BEGIN_SRC sql :results silent
DROP TABLE IF EXISTS calificaciones;

CREATE TABLE calificaciones (
    usuario TEXT NOT NULL,
    drama REAL NOT NULL,
    ciencia_ficcion REAL NOT NULL,
    documental REAL NOT NULL
);

INSERT INTO calificaciones (usuario, drama, ciencia_ficcion, documental) VALUES
    ('Ana',    4.5, 2.0, 5.0),
    ('Bruno',  2.0, 5.0, 1.5),
    ('Carla',  4.0, 2.5, 4.5),
    ('Daniel', 1.5, 4.5, 2.0),
    ('Elena',  3.5, 3.5, 4.0);
#+END_SRC

#+NAME: consulta_preferencias
#+BEGIN_SRC sql
SELECT usuario, drama, ciencia_ficcion, documental
FROM calificaciones
ORDER BY usuario;
#+END_SRC

* Paso 2: Procesamiento y Métricas en Python 3
El siguiente bloque recibe automáticamente la tabla generada por =consulta_preferencias= mediante la directiva =:var tabla=consulta_preferencias=.

#+NAME: calculo_distancias
#+BEGIN_SRC python :var tabla=consulta_preferencias
import numpy as np

# Separar nombres de usuarios y matriz de características X
usuarios = [fila[0] for fila in tabla]
X = np.array([fila[1:] for fila in tabla], dtype=float)

# Cálculo vectorial de la matriz de distancias Euclidianas (L2)
diferencias = X[:, np.newaxis, :] - X[np.newaxis, :, :]
D_L2 = np.sqrt(np.sum(diferencias ** 2, axis=-1))

print("Matriz de datos X (dimensiones {}):".format(X.shape))
print(X)
print("\nMatriz de distancias Euclidianas D:")
np.set_printoptions(precision=3, suppress=True)
print(D_L2)
#+END_SRC

* Paso 3: Visualización Reproducible
Generamos un gráfico en disco y Org-mode lo enlaza directamente en el documento.

#+NAME: grafica_usuarios
#+BEGIN_SRC python :var tabla=consulta_preferencias :results file
import numpy as np
import matplotlib.pyplot as plt

usuarios = [fila[0] for fila in tabla]
X = np.array([fila[1:] for fila in tabla], dtype=float)

fig, ax = plt.subplots(figsize=(6, 4))
scatter = ax.scatter(X[:, 0], X[:, 1], c=X[:, 2], cmap="viridis", s=120, edgecolors="black")

for i, nombre in enumerate(usuarios):
    ax.annotate(nombre, (X[i, 0] + 0.08, X[i, 1] + 0.08), fontsize=10)

cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label("Calificación Documental")
ax.set_xlabel("Drama")
ax.set_ylabel("Ciencia Ficción")
ax.set_title("Espacio de Preferencias de Usuarios")
ax.grid(True, linestyle="--", alpha=0.5)

ruta_salida = "preferencias_usuarios.png"
plt.tight_layout()
plt.savefig(ruta_salida, dpi=150)
plt.close()

print(ruta_salida)
#+END_SRC

* Ejercicios para el Estudiante
1. Modifica el bloque =calculo_distancias= para calcular también la matriz de distancias de Manhattan ($L_1$) y la similitud coseno $\frac{\mathbf{x}_i \cdot \mathbf{x}_j}{\|\mathbf{x}_i\|_2 \|\mathbf{x}_j\|_2}$.
2. Agrega una nueva consulta SQL que filtre únicamente a los usuarios con promedio general mayor a $3.5$ y pásala a un bloque de Python.
3. Exporta este archivo a PDF usando =C-c C-e l p= y verifica que las ecuaciones, tablas y figuras se compilen correctamente.