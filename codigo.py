print("________calculadora________")

numero_2 = 0
resultado = 0
operacion = 0
repit = 1

while repit is 1 :

    numero_1 = resultado

    if numero_1 == 0 :
        numero_1 = int (input("ingrse el primer digito  "))


    numero_2 = int(input("ingrese el segundo digito  "))

    print("seleccione la operacion a realizar: 1.suma 2.resta 3.multiplicacion 4.division")

    operacion = int(input("\ningrese tipo de operacion  "))



    if operacion == 1:
        resultado = numero_1 + numero_2
    elif operacion == 2:
        resultado = numero_1 - numero_2
    elif operacion == 3:
        resultado = numero_1 * numero_2
    elif operacion == 4:
        resultado = numero_1 / numero_2

    print (resultado)

    repit = int(input ("para continuar seleccione (2) y si quiere terminar seleccione (1)"))
