import os
os.system('cls')

def producto(a, b):
    if not isinstance(a, int) or not isinstance(b, int):
        raise ValueError("Ambos valores deben ser enteros.")
    return a * b

print(producto(2, 3))