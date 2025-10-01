import os
os.system('cls')

def fibonacci(n):
    if type(n) is not int or n < 0:
        raise ValueError("n debe ser un entero mayor o igual que cero.")
    
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    return fibonacci(n - 1) + fibonacci(n - 2)

try:
    numero = 5
    resultado = fibonacci(numero)
    print(f"Resultado de la sucesión de Fibonacci para n={numero}: {resultado}")
except ValueError as e:
    print("Error:", e)