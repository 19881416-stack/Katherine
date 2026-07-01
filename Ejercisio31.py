# Contraseña a validar
contraseña = "Python3.9!"

# Variables para verificar requisitos
tiene_mayuscula = False
tiene_numero = False
tiene_especial = False

# Revisar cada carácter de la contraseña
for caracter in contraseña:
    if caracter.isupper():
        tiene_mayuscula = True
    if caracter.isdigit():
        tiene_numero = True
    if not caracter.isalnum():
        tiene_especial = True

# Validar la contraseña
if len(contraseña) >= 8 and tiene_mayuscula and tiene_numero and tiene_especial:
    print("Contraseña segura")
else:
    print("Contraseña no segura")