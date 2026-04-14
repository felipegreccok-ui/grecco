import os
import time
os.system("cls")
X = int(input("¿Cuantas personas? ")) 
i = 1
while i <= X:
    time.sleep(1)
    os.system("cls")
    nombre = input("¿Cual es tu nombre? ")
    edad = int(input("¿Cual es tu edad? "))
    if edad >= 18:
        print("Eres mayor de edad")
    else:
        print("Eres menor de edad")
    i = i + 1




