import os
os.system('cls')

def invertir_lista(lista):
    if not isinstance(lista, list):
        raise TypeError("Se requiere una lista.")
    
    if not lista:
        return []
    return [lista[-1]] + invertir_lista(lista[:-1])

print("Lista invertida:", invertir_lista([1, 2, 3, 4]))