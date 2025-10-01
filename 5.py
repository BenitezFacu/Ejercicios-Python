import os
os.system('cls')

def romano_a_decimal(cadena):
    if type(cadena) is not str:
        raise TypeError("El valor debe ser una cadena con números romanos.")

    valores = {'I': 1,'V': 5,'X': 10,'L': 50,'C': 100,'D': 500,'M': 1000}

    if len(cadena) == 0:
        return 0
    if len(cadena) == 1:
        return valores[cadena]

    primero, segundo = valores[cadena[0]], valores[cadena[1]]
    if primero < segundo:
        return -primero + romano_a_decimal(cadena[1:])
    else:
        return primero + romano_a_decimal(cadena[1:])

print("Conversión de romano a decimal:", romano_a_decimal("MMVIII"))