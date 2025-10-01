import os
os.system('cls')

def minimo_comun_multiplo(a, b, factor=1):
    if not (isinstance(a, int) and isinstance(b, int)) or a < 0 or b < 0:
        raise ValueError("Se requieren dos enteros no negativos.")
    
    if (a * factor) % b == 0:
        return a * factor
    return minimo_comun_multiplo(a, b, factor + 1)

print("Mínimo común múltiplo:", minimo_comun_multiplo(4, 3))