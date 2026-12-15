"""
Nombre: suceciones.pu
Fecha: 12 de Febrero de 2026
Autores: Adianez Arhely Gamboa Rivas
         Jose Luis Fraga Almanza
Descripcion: Modulo que contiene definiciones
de sucesiones importantes.

        Sucesiones

1.- Sucesion de R. Perrin.

"""




def periter(n):
    """
     Sucesion de R. Perrin.
     v(0)=0, v(1)=0, v(2)=2; v(n)=v(n-2) + v(n-3) para n>= 3

    """

    v0 = 3
    v1 = 0
    v2 = 2
    temp = 0

    if (n == 0):
        return v0
    if (n == 1):
        return v1
    if (n == 2):
        return v2

    while (n >= 3):
        temp = v1 + v0
        v0 = v1
        v1 = v2
        v2 = temp
        n = n -1

    return temp
