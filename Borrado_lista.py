lista=[10,3,40,23,7]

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

