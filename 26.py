import os
os.system('cls')

def colocar_reinas(tamaño, fila=0, tablero=None, amenazas=None):
    if tablero is None:
        tablero = []
    if amenazas is None:
        amenazas = set()
    
    if fila == tamaño:
        return tablero
    
    for col in range(tamaño):
        if (fila, col) not in amenazas:
            nuevo_tablero = tablero.copy()
            nuevo_tablero.append((fila + 1, col + 1))
            
            nuevas_amenazas = amenazas.copy()
            for i in range(tamaño):
                nuevas_amenazas.add((fila, i))
                nuevas_amenazas.add((i, col))
                if fila + i < tamaño and col + i < tamaño: nuevas_amenazas.add((fila + i, col + i))
                if fila + i < tamaño and col - i >= 0: nuevas_amenazas.add((fila + i, col - i))
                if fila - i >= 0 and col + i < tamaño: nuevas_amenazas.add((fila - i, col + i))
                if fila - i >= 0 and col - i >= 0: nuevas_amenazas.add((fila - i, col - i))
            
            resultado = colocar_reinas(tamaño, fila + 1, nuevo_tablero, nuevas_amenazas)
            if resultado is not None:
                return resultado
    
    return None

print("Problema de las 8 reinas:")
print(colocar_reinas(8))
