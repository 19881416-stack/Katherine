# Lados del triángulo
lado1, lado2, lado3 = 5, 5, 5

# Verificar si es un triángulo válido
if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    
    # Clasificar el tipo de triángulo
    if lado1 == lado2 == lado3:
        print("Es un triángulo equilátero")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Es un triángulo isósceles")
    else:
        print("Es un triángulo escaleno")

else:
    print("No es un triángulo válido")