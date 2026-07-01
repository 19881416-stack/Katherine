# Número decimal
decimal = 42

# Guardar los residuos
binario = ""

# Convertir a binario usando while
while decimal > 0:
    residuo = decimal % 2
    binario = str(residuo) + binario
    decimal = decimal // 2

# Mostrar el resultado
print("Binario:", binario)