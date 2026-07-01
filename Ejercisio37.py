# Números para calcular el MCD
a, b = 48, 18

# Aplicar algoritmo de Euclides
while b != 0:
    a, b = b, a % b

# Mostrar el resultado
print("MCD:", a)