import os
os.system('cls')

def reversa(texto):
    if type(texto) is not str:
        raise TypeError("Se esperaba una cadena de caracteres.")
    
    if len(texto) <= 1:
        return texto
    return reversa(texto[1:]) + texto[0]

print("Palabra invertida:", reversa("skibidi"))