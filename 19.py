import os
os.system('cls')

def secuencia_recursiva(n):
    if not isinstance(n, int) or n < 1:
        raise ValueError("Se requiere un número entero positivo.")
    
    if n == 1:
        return 2
    return n + 1 / secuencia_recursiva(n - 1)

print("\nResultado de la secuencia:", secuencia_recursiva(2))