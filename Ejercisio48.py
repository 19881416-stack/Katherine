# Inventario con diccionario, listas y tuplas
inventario = {
    "Laptop": [(800, 5)],
    "Mouse": [(25, 2)],
    "Teclado": [(50, 10)]
}

# Calcular valor total del inventario
total = 0

for producto, datos in inventario.items():
    for precio, stock in datos:
        total += precio * stock

# Buscar productos con bajo stock
bajo_stock = []

for producto, datos in inventario.items():
    for precio, stock in datos:
        if stock < 3:
            bajo_stock.append(producto)

# Mostrar resultados
print("Valor total:", total)
print("Bajo stock:", bajo_stock)