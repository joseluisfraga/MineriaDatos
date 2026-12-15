"""
Nombre: principal.py
Fecha: 12 de Febrero de 2025
Autor: Adianez Arhely Gamboa Rivas
       Jose Luis Fraga Almanza
Descripcion: Programa principal que utiliza el módulo llamado: sucesiones.

El modulo sucesiones tiene un metodo definido llamado PerrinIter, éste
calcula valores para v(n) para valores de n >= 3.

La funcion principal calcula valores para $q_{n}$ y lo que se quiere observar
es que si, qn converge lo hara para una raiz del polinomio:

                               x^{3} - x - 1 = 0 

"""

# ---- Librerias --------------------------------------
import sucesiones
#------------------------------------------------------


def main():

    q = 0.0
    n = 3
    print("n\t q\n")
    print("-------------------")
    
    while (n <= 50):
        q = sucesiones.periter(n)/sucesiones.periter(n-1)
        print("%d\t %f\n"%(n,q))
        n = n + 1
    


if __name__ == '__main__':
    main()



