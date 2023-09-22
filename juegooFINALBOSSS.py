import random

print("\nBIENVENIDO JUGADOR\n"
      "Te despiertas en mitad del bosque, la luna llena ilumina la noche. Intentas recordar qué ha sucideido y cómo has llegado"
      " hasta aquí.\nDe repente oyes un ruido entre las ramas y sales corriendo a través de unos árboles.\n"
      "Llegas a una roca y ves que tiene escrita una inscripción que pone:\n"
      "Si sigues por el camino de la derecha, encortrarás al gran dragón.\n"
      "Si vas hacia la izquierda, el zorro de mil colas te guiará.  ")

direccion = input("Es hora de elegir. ¿A dónde vas? (I/D)  ")
if direccion == "D":
    print("Has elegido ir en busca del gran dragón.\n"
          "Sigues por el camino indicado por la roca y en el suelo encuentras un amuleto en forma de calavera.")
    amuleto = input("¿Te llevas el amuleto? Tiene mala pinta (si/no)")
    calavera = False
    if amuleto == "si":
        calavera = True
    print("De repente notas una extraña energia a tu alrededor."
              "Notas un extraño poder.\n"
              "Una figura se planta delante de ti. Es como una especie de demonio alado. Intuyes que puede ser el Gran Dragón.\n"
              "Este ser te ofrece un trato para pactar con él. A cambio obtendrás un inmenso poder.\n")
    numero = random.randint (1,10)
    acertijo = int(input("El medio demonio te pregunta cuanto es 10 + {}.  ".format(numero)))
    if numero + 10 == acertijo:
        print("Te conviertes en un gran demonio y tu alma muere.\n"
                  "FIN.")
        exit()
    elif numero + 10 != acertijo and calavera:
            print(" El Gran Dragón está muy cabreado pero tu le ofreces el amuleto a cambio.\n"
                  "De repente, desaparece.\n"
                  "Intentas buscar otro camino pero suena la alarma y comprendes que ha sido un estupido sueño.\n"
                  "FIN. ")
    else:
        print("La única opción para salvarte era entregandole su amuleto, pero no lo cogiste. Mueres agonizando.\n "
              "FIN.")

elif direccion == "I":
        print("Has elegido buscar la ayuda divina del zorro de mil colas (Kitsune)\n"
              "El zorro de mil colas te revela que todo es un sueño y despiertas con una inmensa paz interior.\n"
              "FIN. ")