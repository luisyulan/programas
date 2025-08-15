lista=[10,3,40,23,7]


print(lista)
#For para imprimir lista 
"""for i in lista:
    print(i)
for i in range (len(lista)):
    print(lista[i])
"""
#Suma de elementos de la lista 
"""suma=0
mayor=lista[0]
for i in lista:
    suma=suma+i
    if (mayor > i):
       print("cambio de mayor")
    else:
        mayor=i
print(f"La suma del arreglo es {suma}")
print(f"El numero mayor es {mayor}")"""
#Agregar elementos a la lista
lista.append(9)
print(lista)
# Eliminar elemento de la lista 
lista.pop(2)
print(lista)