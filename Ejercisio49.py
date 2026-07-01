# Registro de calificaciones
registro = {
    "Ana": {
        "Matemática": [80, 90, 85],
        "Inglés": [75, 85, 90]
    },
    "Luis": {
        "Matemática": [70, 80, 75],
        "Inglés": [90, 85, 95]
    }
}

# Promedio por estudiante
for estudiante, materias in registro.items():
    suma = 0
    cantidad = 0

    for notas in materias.values():
        suma += sum(notas)
        cantidad += len(notas)

    print("Promedio de", estudiante, ":", suma / cantidad)

# Promedio por materia
materias = {}

for estudiante in registro:
    for materia, notas in registro[estudiante].items():
        if materia not in materias:
            materias[materia] = []
        materias[materia].extend(notas)

for materia, notas in materias.items():
    print("Promedio de", materia, ":", sum(notas) / len(notas))