# Mensaje y desplazamiento
mensaje = "Hola Mundo"
desplazamiento = 3

# Función para cifrar
def cifrar(texto, desplazamiento):
    resultado = ""

    for letra in texto:
        if letra.isalpha():
            codigo = ord(letra) + desplazamiento

            if letra.isupper():
                if codigo > ord("Z"):
                    codigo -= 26
            else:
                if codigo > ord("z"):
                    codigo -= 26

            resultado += chr(codigo)
        else:
            resultado += letra

    return resultado

# Mostrar mensaje cifrado
print(cifrar(mensaje, desplazamiento))