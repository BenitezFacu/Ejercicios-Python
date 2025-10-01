import numpy as np
import random
import os
os.system('cls')

def generar_laberinto(tamaño):
    if not isinstance(tamaño, int) or tamaño < 1:
        raise ValueError("El tamaño debe ser un entero positivo.")
    
    lab = np.ones((tamaño, tamaño), dtype=int)
    x, y = 0, 0
    lab[x, y] = 0

    while x < tamaño - 1 or y < tamaño - 1:
        if x == tamaño - 1:
            y += 1
        elif y == tamaño - 1:
            x += 1
        else:
            if random.choice([True, False]):
                x += 1
            else:
                y += 1
        lab[x, y] = 0

    for i in range(tamaño):
        for j in range(tamaño):
            if lab[i, j] != 0:
                lab[i, j] = random.choice([0, 1])
    
    return lab

def resolver_laberinto(lab, x=0, y=0, camino=None, visitados=None):
    if camino is None:
        camino = []
    if visitados is None:
        visitados = set()
    
    if x < 0 or x >= len(lab) or y < 0 or y >= len(lab[0]) or lab[x][y] == 1:
        return None
    if (x, y) in visitados:
        return None

    camino.append([x, y])
    visitados.add((x, y))

    if x == len(lab) - 1 and y == len(lab[0]) - 1:
        return camino

    for dx, dy in [(1,0), (0,1), (-1,0), (0,-1)]:
        resultado = resolver_laberinto(lab, x + dx, y + dy, camino.copy(), visitados.copy())
        if resultado is not None:
            return resultado
    
    return None

esquema = generar_laberinto(10)
print("Laberinto generado:\n", esquema, "\n")
print("Camino encontrado:\n", resolver_laberinto(esquema), "\n")
