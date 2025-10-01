import os
os.system('cls')

def buscar_sable(mochila, indice=0):
    if not isinstance(mochila, list):
        raise TypeError("Se requiere una lista de objetos.")
    
    if indice >= len(mochila):
        return "No se ha encontrado el sable de luz", f"Objetos revisados: {mochila}"
    
    if mochila[indice] == "Sable":
        return "Se encontró el sable de luz", f"Fue necesario revisar {indice} objetos"
    
    return buscar_sable(mochila, indice + 1)

mochila1 = ["Agua", "Comida", "Mapa", "Sable", "Comunicador"]
mochila2 = ["Agua", "Comida", "Mapa", "Comunicador"]

print("Ejemplo con sable:", buscar_sable(mochila1))
print("Ejemplo sin sable:", buscar_sable(mochila2))