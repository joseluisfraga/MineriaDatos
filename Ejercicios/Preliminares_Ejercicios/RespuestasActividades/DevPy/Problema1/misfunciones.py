'''
Nombre: fun_cuad1.py
Fecha: 18 de Diciembre de 2025
Autor: Jose Luis Fraga Almanza
Descripción: Implementación de las funciones:

      f(x) = 2x^{2} + 1
      f(x) = pi^{x} - x^{pi}

Datos de entrada: El valor de x que es la variable independiente.
Salida: El valor de y que es la variable dependiente.

En ambos casos la variable es de tipo real.

'''
import math


def fun_cuad1(x):
    y = 2*x**(2) + 1
    return y

def fun_pix(x):
    y = math.pi**(x) - x**(math.pi)
    return y

def fun_raiz(x):
    y = math.sqrt(1-x**(2))
    return y
