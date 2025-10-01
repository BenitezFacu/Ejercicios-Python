import os
os.system('cls')

def pascal(niveles, triangulo=[[1],[1,1]]):
    if not isinstance(niveles, int) or niveles < 1:
        raise ValueError("El número de niveles debe ser un entero positivo.")
    
    if len(triangulo) == niveles:
        for fila in triangulo:
            print(*fila)
        return triangulo

    nueva_fila = [1]
    for i in range(1, len(triangulo[-1])):
        nueva_fila.append(triangulo[-1][i-1] + triangulo[-1][i])
    nueva_fila.append(1)
    
    triangulo.append(nueva_fila)
    return pascal(niveles, triangulo)

print("Pirámide de Pascal con n niveles:")
pascal(7)