# Números iniciales
a, b, c = 15, 8, 22

# Comparar e intercambiar números
if a > b:
    a, b = b, a

if a > c:
    a, c = c, a

if b > c:
    b, c = c, b

# Mostrar números ordenados
print(a, b, c)