import os
os.system('cls')

def contar_digitos(num):
    if not isinstance(num, int) or num < 0:
        raise ValueError("Se requiere un número entero no negativo.")
    
    if num < 10:
        return 1
    return 1 + contar_digitos(num // 10)

print("Cantidad de dígitos:", contar_digitos(67))