import string

texto_usuario = input ("Introduzca un texto:  ")
espacios = 0
puntos = 0
comas = 0
mayusculas = 0

for letra in texto_usuario:
    if letra == " ":
        espacios += 1
    elif letra == ",":
        comas += 1
    elif letra == ".":
        puntos += 1
    elif letra in string.ascii_uppercase:
        mayusculas += 1

print("Espacios {} , puntos {} , comas {} , mayusculas {} .".format(espacios, puntos, comas, mayusculas))