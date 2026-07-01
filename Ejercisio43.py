# Lista de números
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Crear listas de pares e impares
pares = []
impares = []

# Separar números
for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

# Mostrar el resultados
print("Pares:", pares)
print("Impares:", impares)