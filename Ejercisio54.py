# Texto a analizar
texto = """Python es un lenguaje de programación. Es muy popular en la actualidad. Python es versátil."""

# Separar palabras
palabras = texto.replace(".", "").split()

# Contar palabras
total_palabras = len(palabras)

# Frecuencia de palabras
frecuencia = {}

for palabra in palabras:
    frecuencia[palabra] = frecuencia.get(palabra, 0) + 1

# Palabra más frecuente
mas_frecuente = max(frecuencia, key=frecuencia.get)

# Longitud promedio
promedio = sum(len(palabra) for palabra in palabras) / total_palabras

# Contar oraciones
oraciones = texto.split(".")

# Mostrar resultados
print("Total de palabras:", total_palabras)
print("Palabra más frecuente:", mas_frecuente)
print("Longitud promedio:", promedio)
print("Oraciones:", len(oraciones)-1)