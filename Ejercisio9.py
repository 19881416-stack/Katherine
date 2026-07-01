texto = "Hola Mundo Python"

contador = 0
texto = texto.lower()

for letra in texto:
    if letra in "aeiou":
        contador += 1

print(contador)