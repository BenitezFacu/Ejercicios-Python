import os
os.system('cls')

def raiz_cuadrada_entera(num, candidato=1):
    if not isinstance(num, int) or num < 0:
        raise ValueError("Se requiere un número entero no negativo.")
    
    if num in (0, 1):
        return num
    if candidato ** 2 == num:
        return candidato
    return raiz_cuadrada_entera(num, candidato + 1)

print("Raíz cuadrada:", raiz_cuadrada_entera(4))