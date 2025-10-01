import os
os.system('cls')

def maximo_comun_divisor(a, b):
    if not (isinstance(a, int) and isinstance(b, int)) or a < 0 or b < 0:
        raise ValueError("Se requieren dos enteros no negativos.")
    
    if b == 0:
        return a
    return maximo_comun_divisor(b, a % b)

print("Máximo común divisor:", maximo_comun_divisor(4, 12))