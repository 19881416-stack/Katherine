lado1 = 3
lado2 = 4
lado3 = 5

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
    print(f"Los lados {lado1}, {lado2}, {lado3} forman un triángulo válido")
else:
    print(f"Los lados {lado1}, {lado2}, {lado3} no forman un triángulo válido")