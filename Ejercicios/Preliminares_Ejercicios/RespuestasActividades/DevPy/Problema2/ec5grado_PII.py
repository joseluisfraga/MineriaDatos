
# --- Libreria -------------------------------------------------------
import math

# --- Variables -----------------------------------------------------
indicador = True
numiter = 0
error = 0.0

# --- Pedimento del valor inicial ----------------------------------
x0 = float(input("Introduzca un valor inicial para x: "))

# --- Proceso Iterativo --------------------------------------------
while indicador:
    numiter = numiter + 1

    if (numiter == 50):
        indicador = False

    x = (10 - x0**(5))**(0.5)  # Expresion Modificada

    if (x > 0):
        xraiz = x**(0.2)
       # print("%d \t %f"%(numiter,xr))
        print("Iter: %d"%(numiter))
        print("\t x = %f"%(xraiz))
        error = math.fabs(xraiz - x0)

        if (error > 0.00001):
            x0 = xraiz
        else:
            indicador = False
            print("Raiz: %f"%(xraiz))
            print("Num. Iteraciones: %d"%(numiter))
    else:
        indicador = False
        print("Numero Fuera de Rango")
        print("Intenta con otro valor inicial")

if (numiter == 50) or (error > 0.00001):
    print("Convergencia no obtenida tras 50 iteraciones")
