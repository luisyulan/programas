"""
Creación de menú con iteracción de listas
1. Imprimir lista
2. Aumentar la lista
3. Borrar elemento de la lista 
4. Sumar elementos de la lista
5. Salir 
"""
condicion=0
lista=[4,25,15,60]
while (condicion != 5):
    print("1.Imprimir lista ")
    print("2. Aumentar la lista")
    print("3. Borrar elemento de la lista ")
    print("4. Sumar elementos de la lista")
    print("5. salir")
    condicion=int(input("Escoja una opcion de las 5: "))
    if (condicion == 1):
        print(lista)
    elif (condicion == 2):
        num=int(input("Ingrese el numero para agregar a la lista: "))
        lista.append(num)
        print(lista)
    elif (condicion == 3):
        print(lista)
        #Ingreso de numero a borrar 
        num=int(input("Ingresa numero a borrar: "))
        #variable para saber parametro index 
        elimina=0
        for i in range(len(lista)):
            if (lista[i] == num):
                elimina=i
        #Elimino elemento seleccionado 
        lista.pop(elimina)
        #Presento lista con elemento borrado 
        print(lista)
    elif (condicion == 4):
        suma=0
        for i in lista:
            suma=suma+i
            
        print(f"La suma del arreglo es {suma}")



print("Sali del bucle cierro el programa")