# Lista de tareas
tareas = []

# Agregar tareas
tareas.append({"tarea": "Estudiar Python", "prioridad": 2, "estado": "Pendiente"})
tareas.append({"tarea": "Hacer tarea", "prioridad": 1, "estado": "Pendiente"})

# Completar tarea
tareas[0]["estado"] = "Completada"

# Eliminar tarea
tareas.pop(1)

# Ordenar por prioridad
tareas.sort(key=lambda x: x["prioridad"])

# Mostrar tareas
print(tareas)
