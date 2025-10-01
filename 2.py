import os
os.system('cls')

def suma_hasta(n):
    if type(n) is not int or n < 0:
        raise ValueError("n debe ser un entero positivo o cero.")
    return n * (n + 1) // 2

print(suma_hasta(5))