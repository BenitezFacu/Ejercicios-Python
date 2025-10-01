import os
os.system('cls')

def potencia(base, exp):
    if not (isinstance(base, int) and isinstance(exp, int)):
        raise TypeError("Ambos argumentos deben ser enteros.")

    if exp == 0:
        return 1
    if base == 0:
        return 0
    if exp > 0:
        return base * potencia(base, exp - 1)
    else:
        return 1 / (base * potencia(base, -exp - 1))

try:
    print("Resultado:", potencia(2, 4))
except Exception as err:
    print("Error:", err)
