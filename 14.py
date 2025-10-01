import os
os.system('cls')

def suma_digitos(numero):
    if not isinstance(numero, int) or numero < 0:
        raise ValueError("Se requiere un número entero no negativo.")
    
    if numero < 10:
        return numero
    return (numero % 10) + suma_digitos(numero // 10)

print("Suma de los dígitos:", suma_digitos(67))