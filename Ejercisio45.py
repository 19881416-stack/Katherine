# Diccionarios
dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"b": 15, "c": 25, "d": 35}

# Combinar diccionarios
fusion = dict1.copy()

for clave, valor in dict2.items():
    fusion[clave] = fusion.get(clave, 0) + valor

# Mostrar resultado
print(fusion)