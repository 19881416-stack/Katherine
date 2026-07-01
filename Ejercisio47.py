# Texto a contar
texto = "programacion en python"

# Crear diccionario de frecuencias
frecuencia = {}

# Contar caracteres
for caracter in texto:
    frecuencia[caracter] = frecuencia.get(caracter, 0) + 1

# Mostrar resultado
print(frecuencia)