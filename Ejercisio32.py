# Número a verificar
numero = 17

# Variable para saber si es primo
es_primo = True

# Verificar si el número es primo
if numero <= 1:
    es_primo = False
else:
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            es_primo = False
            break

if es_primo:
    print("Es un número primo")
else:
    print("No es un número primo")