import os
os.system('cls')

def invertir_numero(numero, resultado=0):
    if not isinstance(numero, int) or numero < 0:
        raise ValueError("Se requiere un número entero no negativo.")
    
    if numero == 0:
        return resultado
    return invertir_numero(numero // 10, resultado * 10 + numero % 10)

print("Número invertido:", invertir_numero(67))