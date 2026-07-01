# Lista con sublistas
anidada = [[1, 2], [3, 4, 5], [6]]

# Crear lista plana
plana = []

# Recorrer las sublistas
for lista in anidada:
    for elemento in lista:
        plana.append(elemento)

# Mostrar el resultado
print(plana)