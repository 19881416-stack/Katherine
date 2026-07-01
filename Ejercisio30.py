# Jugadas de los jugadores
jugador1 = "piedra"
jugador2 = "tijeras"

# Validar entradas
opciones = ["piedra", "papel", "tijeras"]

if jugador1 in opciones and jugador2 in opciones:

    # Determinar ganador
    if jugador1 == jugador2:
        print("Empate")
    elif (jugador1 == "piedra" and jugador2 == "tijeras") or \
         (jugador1 == "papel" and jugador2 == "piedra") or \
         (jugador1 == "tijeras" and jugador2 == "papel"):
        print("Gana jugador 1")
    else:
        print("Gana jugador 2")

else:
    print("Entrada no válida")