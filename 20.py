import os
os.system('cls')

def buscar_centinela(lista, valor, indice=0):
    if not isinstance(lista, list):
        raise TypeError("Se requiere una lista.")
    
    if indice == len(lista):
        return f"{valor} no se encuentra en la lista"
    
    if lista[indice] == valor:
        return f"El número {valor} se encuentra en la posición {indice + 1}"
    
    return buscar_centinela(lista, valor, indice + 1)

mi_lista = [1, 2, 3, 4]
print("Ejemplo verdadero:", buscar_centinela(mi_lista, 2))
print("Ejemplo no encontrado:", buscar_centinela(mi_lista, 50))
