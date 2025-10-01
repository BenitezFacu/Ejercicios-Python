import os
os.system('cls')

def serie_fraccionaria(num):
    if type(num) is not int or num <= 0:
        raise ValueError("El argumento debe ser un entero positivo.")

    if num == 1:
        return 1
    return 1 / num + serie_fraccionaria(num - 1)

print("Resultado de la serie:", serie_fraccionaria(2))