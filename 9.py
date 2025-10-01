import os
os.system('cls')

def log_recursivo(x, base):
    if not (isinstance(x, (int, float)) and isinstance(base, int)):
        raise TypeError("Los argumentos deben ser un número (x) y una base entera.")
    if x < 1 or base <= 1:
        raise ValueError("x debe ser >= 1 y la base mayor que 1.")
    
    if x == 1:
        return 0
    return 1 + log_recursivo(x / base, base)

print("Logaritmo recursivo:", log_recursivo(16, 2))