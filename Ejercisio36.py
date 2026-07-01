texto = "Anita lava la tina"

# Quitar espacios y convertir a minúsculas
texto = texto.replace(" ", "").lower()

# Variable para saber si es palíndromo
es_palindromo = True

# Comparar caracteres usando un bucle
for i in range(len(texto) // 2):
    if texto[i] != texto[-i-1]:
        es_palindromo = False
        break

# Mostrar resultado
if es_palindromo:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")