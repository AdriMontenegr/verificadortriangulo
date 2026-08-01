def verificar (): 
    a = input("Ingrese lado a: ") 
    b = input("Ingrese lado b: ") 
    c = input("Ingrese lado c: ") 

    if a == b and b == c:
       print ("El triangulo es Equilatero")

    if a == b or b == c or c == a:
       if c != a or a != b or c != b:
          print ("El triangulo es Isoceles")

    if a != b and c != a:
       print ("El triangulo es escaleno") 

    input("\nPresione Enter para continuar...")

import os

while True: 
    os.system("cls" if os.name == "nt" else "clear")

    print ("1: Verificar triangulo")
    print ("2: Salir")
    x = input ("Seleccione una opcion: ")

    if x == "1":
        verificar ()
    else:  
        break

