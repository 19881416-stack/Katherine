# Número de filas
filas = 4

# Crear la pirámide de números
for i in range(1, filas + 1):
    espacios = " " * (filas - i)
    numeros = ""

    for j in range(1, i + 1):
        numeros += str(j)

    for j in range(i - 1, 0, -1):
        numeros += str(j)

    print(espacios + numeros)