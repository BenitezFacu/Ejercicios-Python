import os
os.system('cls')

def mostrar_matriz(matriz, fila=0, columna=0):
    if not isinstance(matriz, list) or not all(isinstance(f, list) for f in matriz):
        raise TypeError("Se requiere una matriz (lista de listas).")
    
    if fila == len(matriz):
        return
    if columna == len(matriz[0]):
        print()
        mostrar_matriz(matriz, fila + 1, 0)
    else:
        print(matriz[fila][columna], end=' ')
        mostrar_matriz(matriz, fila, columna + 1)

print("Matriz leída:")
mostrar_matriz([[1, 2, 3], [4, 5, 6], [7, 8, 9]])