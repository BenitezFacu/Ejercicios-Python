import os
os.system('cls')

def busqueda_binaria(lista, valor, desplazamiento=0):
    if not isinstance(lista, list):
        raise TypeError("Se requiere una lista.")
    if not lista:
        return f"{valor} no se encuentra en la lista"
    
    mitad = len(lista) // 2
    if lista[mitad] == valor:
        return f"{valor} se encuentra en la posición {desplazamiento + mitad + 1}"
    elif valor < lista[mitad]:
        return busqueda_binaria(lista[:mitad], valor, desplazamiento)
    else:
        return busqueda_binaria(lista[mitad + 1:], valor, desplazamiento + mitad + 1)

mi_lista = [1,2,3,4,5,6,7,8,9,10]

print("Ejemplo primera mitad:", busqueda_binaria(mi_lista, 6))
print("Ejemplo segunda mitad:", busqueda_binaria(mi_lista, 7))
print("Ejemplo no encontrado:", busqueda_binaria(mi_lista, 67))