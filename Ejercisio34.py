# Número a sumar
numero = 1234

# Guardar la suma de los dígitos
suma = 0

# Extraer cada dígito con while
while numero > 0:
    suma += numero % 10
    numero = numero // 10

print("Suma de dígitos:", suma)