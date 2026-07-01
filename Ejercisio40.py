# Lista y posiciones de rotación
lista = [1, 2, 3, 4, 5]
k = 2

# Ajustar k si es mayor que la longitud
k = k % len(lista)

# Rotar la lista a la derecha
rotada = lista[-k:] + lista[:-k]

# Mostrar el resultado
print(rotada)