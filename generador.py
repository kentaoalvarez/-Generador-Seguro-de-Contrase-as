import random
import string

print("=== GENERADOR SEGURO DE CONTRASEÑAS ===")

while True:

    longitud = int(input("Ingrese la longitud de la contraseña: "))

    caracteres = ""

    mayusculas = input("¿Desea incluir mayúsculas? (s/n): ")
    if mayusculas.lower() == "s":
        caracteres += string.ascii_uppercase

    minusculas = input("¿Desea incluir minúsculas? (s/n): ")
    if minusculas.lower() == "s":
        caracteres += string.ascii_lowercase

    numeros = input("¿Desea incluir números? (s/n): ")
    if numeros.lower() == "s":
        caracteres += string.digits

    simbolos = input("¿Desea incluir símbolos? (s/n): ")
    if simbolos.lower() == "s":
        caracteres += string.punctuation

    if caracteres == "":
        print("Debe seleccionar al menos un tipo de carácter.")
        continue

    contrasena = ""

    for i in range(longitud):
        contrasena += random.choice(caracteres)

    print("\nContraseña generada:")
    print(contrasena)

    repetir = input("\n¿Generar otra contraseña? (s/n): ")

    if repetir.lower() != "s":
        print("Programa finalizado.")
        break
