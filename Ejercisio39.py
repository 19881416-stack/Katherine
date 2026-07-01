# Listas originales
lista1 = [1, 2, 3, 4, 5]
lista2 = [4, 5, 6, 7, 8]

# Encontrar elementos comunes sin duplicados
comunes = list(set(lista1) & set(lista2))

# Mostrar resultado
print(comunes)