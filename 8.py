import os
os.system('cls')

def a_binario(valor):
    if type(valor) is not int or valor < 0:
        raise TypeError("Se requiere un número entero no negativo.")
    
    if valor < 2:
        return str(valor)
    return a_binario(valor // 2) + str(valor % 2)

print("Decimal a binario:", a_binario(7))