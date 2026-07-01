# Rango
inicio, fin = 10, 50

# Función para verificar si es primo
def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Crear lista de números primos
primos = [n for n in range(inicio, fin + 1) if es_primo(n)]

print(primos)