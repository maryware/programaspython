print("\n Bienvenido a el gran Quiz sobre Gymbros.\n")

puntuacion = 0

opcion1 = input("Cuando toca dia de pierna...\n"
                "A- Hago pecho\n"
                "B- Hago extensiones y pa casa\n"
                "C- Hago un 10x10 de Squat y 100 accesorios.\n")

if opcion1 == "A":
    puntuacion = puntuacion + 0

elif opcion1 == "B":
    puntuacion = puntuacion + 5

elif opcion1 == "C":
    puntuacion = puntuacion + 10
else:
    print("A vacilar a tu puta casa")
    exit()

opcion2 = input("Si me toca banca...\n"
                "A- Fallo 50 porque ayer tocaba pierna e hice pecho\n"
                "B- La hago sin arco porque eso te jode la espalda\n"
                "C- Tengo una single @9 de spoto con pausa de 5ct.\n")

if opcion2 == "A":
    puntuacion = puntuacion + 0

elif opcion2 == "B":
    puntuacion = puntuacion + 5

elif opcion2 == "C":
    puntuacion = puntuacion + 10
else:
    print("A vacilar a tu puta casa")
    exit()

opcion3 = input("El dia de muerto...\n"
                "A- No hago muerto porque es malo para la espalda y puedes lesionarte\n"
                "B- El sumo es cheating\n"
                "C- Hoy me toca SBD otra vez.\n")

if opcion3 == "A":
    puntuacion = puntuacion + 0

elif opcion3 == "B":
    puntuacion = puntuacion + 5

elif opcion3 == "C":
    puntuacion = puntuacion + 10
else:
    print("A vacilar a tu puta casa")
    exit()


if puntuacion <= 5:
    print("Eres gay y no mereces respeto.")
elif puntuacion == 10:
    print("Eres flaco, te queda camino por recorrer.")
elif 10 < puntuacion <= 20:
    print("Eres un Bodybuilder generico")
else:
    print("Te encanta el Power y amas a Joan Pradells")

