import random

# Generar número aleatorio
numero_secreto = random.randint(1, 100)

intentos = 0
adivinado = False

# Juego de adivinanza
while not adivinado:
    numero = int(input("Adivina el número: "))
    intentos += 1

    if numero == numero_secreto:
        adivinado = True
        print("Correcto, lo adivinaste en", intentos, "intentos")
    elif numero > numero_secreto:
        print("Muy alto")
    else:
        print("Muy bajo")