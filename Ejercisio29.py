# Datos de peso y altura
peso = 70
altura = 1.75

# Calcular el IMC
imc = peso / (altura ** 2)

# Clasificar el IMC
if imc < 18.5:
    print("Bajo peso")
elif imc >= 18.5 and imc <= 24.9:
    print("Peso normal")
elif imc >= 25 and imc <= 29.9:
    print("Sobrepeso")
else:
    print("Obesidad")

# Mostrar el IMC
print("IMC:", imc)