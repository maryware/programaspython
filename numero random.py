import random

print ("Adivina el numero que estoy pensando")
ganador = random.randint (1, 10)
numero = int(input("Dime un numero entre 0 y 10." ))
if numero == ganador:
    print("increible, eres un genio, el numero que estaba pensando es {}".format(numero))
else:
    print(f"No has acertado. El numero ganador era {ganador}")

print("Hasta luego.")





