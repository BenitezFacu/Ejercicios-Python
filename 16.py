import os
os.system('cls')

def sucesion_lineal(indice, contador=0):
    if not isinstance(indice, int) or indice < 0:
        raise ValueError("Se requiere un número entero no negativo.")
    
    if indice == contador + 1:
        return 2 - 3 * contador
    return sucesion_lineal(indice, contador + 1)

print("Valor de la sucesión:", sucesion_lineal(4))