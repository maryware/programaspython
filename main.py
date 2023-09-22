num1=int(input("escribe el primer numero"))
num2=int(input("escribe el segundo numero"))
num3=int(input("escribe el tercer numero"))

print("el numero mas grande entre {}, {} y {} es {}, y el mas pequeño es {}".format(num1, num2, num3,
                                                                                    max(num1, num2, num3),
                                                                                    min(num1, num2, num3)))
