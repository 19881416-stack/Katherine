# Agenda vacía
agenda = {}

# Función para agregar contacto
def agregar(nombre, telefono):
    agenda[nombre] = telefono
    print("Contacto agregado")

# Función para buscar contacto
def buscar(nombre):
    if nombre in agenda:
        print(agenda[nombre])
    else:
        print("Contacto no encontrado")

# Función para eliminar contacto
def eliminar(nombre):
    if nombre in agenda:
        del agenda[nombre]
        print("Contacto eliminado")
    else:
        print("Contacto no existe")

# Ejemplo de uso
agregar("Ana", "123456")
buscar("Ana")
eliminar("Ana")

print(agenda)