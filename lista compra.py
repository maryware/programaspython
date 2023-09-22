lista_de_la_compra = []

input_usuario = None

print("Bienvenido al programa de la lista de la compra.")

while input_usuario != "Q":
     input_usuario = input("Qué desea comprar?  ([Q] para salir) :  ")
     if input_usuario == "Q":
         break
     if input_usuario in lista_de_la_compra:
         print(" {} ya está en la lista.".format(input_usuario))
     else:
         if input("Quieres añadir {} a la lista de la compra?  ".format(input_usuario)) == "si":
             lista_de_la_compra.append(input_usuario)

print("La lista de la compra es")
print(lista_de_la_compra)


