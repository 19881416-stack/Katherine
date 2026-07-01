fibonacci = [0, 1]

for i in range(8):
    siguiente = fibonacci[-1] + fibonacci[-2]
    fibonacci.append(siguiente)

# Convertimos la lista a texto separado por comas
resultado = ", ".join(map(str, fibonacci))
print(f"Secuencia Fibonacci: {resultado}")