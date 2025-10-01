import os
os.system('cls')

def sucesion_division(valor):
    if not isinstance(valor, (int, float)) or valor < 0:
        raise ValueError("Se requiere un número no negativo.")
    
    if valor < 21:
        print(valor)
        return
    
    print(valor, end=" -> ")
    sucesion_division(valor / 4)

print("Sucesión de 5.25 a razón de 4:")
sucesion_division(1376256)