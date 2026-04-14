import os
import time
os.system("cls")

N1 = float(input("Nota 1: "))
N2 = float(input("Nota 2: "))
N3 = float(input("Nota 3: "))
prom =round(float((N1+N2+N3)/3),1)
print("el promedio es: "(prom))
if prom >= 40:  
    print("Aprobado")
else:
    print("Reprobado")
