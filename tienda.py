import os
import time
os.system("cls")    


carrito = 0
i = 1
while i != 0:
    time.sleep(1)
    os.system("cls") 
    print("1.-Lechuga 1000")
    print("2.-Leche 2100")
    print("3.-Atun 1800")
    print("4.-Salir")
    op = int(input("Seleccione un producto: "))
    if op == 1:
        print("el valor mas IVA es:", int(1000*1.19))
        carrito = carrito + 1000*1.19
    elif op == 2:
        print("el valor mas IVA es:", int(2100*1.19))
        carrito = carrito + 2100*1.19
    elif op == 3:
        print("el valor mas IVA es:", int(1800*1.19))
        carrito = carrito + 1800*1.19
    elif op == 4:
        print("Finalizando")
        i = 0
        print("Total: ", int(carrito))