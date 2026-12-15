'''
Nombre: principal.py
Fecha: 18 de Diciembre de 2025
Autor: Jose Luis Fraga Almanza
Descripción: Respuesta al ejercicio 1 del tema de Fundamentos de Python 3.
El problema consiste en construir varias funciones reales de variable real
a saber:

      f(x) = 2x^{2} + 1
      f(x) = pi^{x} - x^{pi}

El usuario debera usar las funciones definicias en misfunciones.py y pedir
valores para la variable independiente en este programa principal.
Es importante utilizar la metodología modular de Python 3 para implementar lo
requerido en el problema.

'''

# -----  Librerias --------------------------------------------------------------
import misfunciones

#--------------------------------------------------------------------------------

print("**PROGRAMA PRINCIPAL PARA EVALUAR LAS FUNCIONES: **")
print("\t 1) f(x) = 2*x**(2) + 1")
print("\t 2) f(x) = pi^{x} - x^{pi}")
print("\t 3) f(x) = sqrt{1 - x^{2}}")
print("------------------------------------------------")

x = float(input("Introduzca un valor real para x: "))
opcion = int(input("Introduzca una opcion: "))

if opcion == 1:
    print("La evaluación de la funcion es: ")
    print("\t 1) f(x) = 2*x**(2) + 1")
    y = misfunciones.fun_cuad1(x)
    print("=====================================")
    print("f(%f) = %f "%(x,y))
elif opcion == 2:
    print("La evaluación de la funcion es: ")
    print("\t 2) f(x) = pi^{x} - x^{pi}")
    y = misfunciones.fun_pix(x)
    print("=====================================")
    print("f(%f) = %f "%(x,y))
elif opcion == 3:
    print("La evaluación de la funcion es: ")
    print("\t 3) f(x) = sqrt(1-x^{2})")
    print("\n")
    if (x <= -1) or (x >= 1):
        print("Tienes problemas en el dominio de f(x)")
    else:
        y = misfunciones.fun_raiz(x)
        print("=====================================")
        print("f(%f) = %f "%(x,y))
else:
    print("¡¡¡ No es una opcion valida !!!")
