# Texto a contar
texto = "hola mundo hola python mundo mundo"

# Separar las palabras
palabras = texto.split()

# Crear diccionario de frecuencias
frecuencia = {}

for palabra in palabras:
    frecuencia[palabra] = frecuencia.get(palabra, 0) + 1

print(frecuencia)