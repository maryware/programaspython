
edad = int(input("Cuantos años tienes?  "))
carnet = input("Tienes algun tipo de carnet? (E=estudiante, P=pensionista o F=familia numerosa):   ")
if ( 25 <= edad <= 35 and carnet == "E") or\
        (edad < 10) or \
        (edad > 65 and carnet == "P") or \
        (carnet == "F"):
    print("Felicidades, tienes un descuento del 20% en tu entrada al zoo!!")
else:
    print("No tienes ningun descuento disponible.")