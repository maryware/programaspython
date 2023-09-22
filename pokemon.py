from random import randint

VIDA_I_PIKA = 100
VIDA_I_SQ = 110

vida_pika = VIDA_I_PIKA
vida_sq = VIDA_I_SQ



print("\n \n Combate pokemon\n \n" )

while vida_sq > 0 and vida_pika > 0:
    print("Turno de Pikachu.")
    ataque_pika = randint (1, 2)
    if ataque_pika == 1:
        print("Pikachu lanza Bola Voltio.\n")
        vida_sq -= 15
    else:
        print("Pikachu lanza Trueno.\n")
        vida_sq -= 10
    print("Ahora tienes {} de vida.\n \n".format(vida_sq))

    habilidad = None
    while habilidad != "A" and habilidad != "B":


        habilidad = input("Es tu turno, elige una habilidad.\n"
          "- Placaje    (A)\n"
          "- Pistola de agua    (B)\n ")
    if habilidad == "A":
        vida_pika -= 10
        print("Has usado Placaje. \nAhora pikachu tiene {} de vida.\n \n ".format(vida_pika))
    elif habilidad == "B":
        vida_pika -= 15
        print("Has usado Pistola de agua.\n"
              "Es muy efectivo.\n"
              "Ahora pikachu tiene {} de vida.\n \n ".format(vida_pika))



