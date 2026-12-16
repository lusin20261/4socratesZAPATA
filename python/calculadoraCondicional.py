print("==============================")
print("mi calculadora")
print("==============================")

while True: 
    print("")
    print("¿Qué operación deseas realizar?")
    print("1.Sumar")
    print("2.restar")
    print("3.Salir")
    print("4.multiplicación")
    print("5.divición") 
    print(".................")


    opcion = input("elige una opcion")

    if opcion == "1":
        num1 = input("ingresa el primer número")
        num1 = int(num1)
        num2 = input("ingresa el segundo número")
        num2 = int(num2)
print("el resultado de la suma es:,num1 + num2")  

        elif opcion== "2":
        num1 = input("ingresa el primer número")
        num1 =int(num1)
        num2=input("ingresa el segudo número")
        num2=int(num2)
        print("el resultado de la resta es : ",  num1-num2 )

    elif opcion == "3":
print("¡Gracias por usar la calculador!")
    break

  else:
print("opcion incorrecta.Intenta. ")

  # Aquí podemos agregar más operaciones ,como multiplicación y división.

print("==========================")
print("    ¡Hasta Pronto!   ")
print("============================")
