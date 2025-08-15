lista2=[ [1,20,45], [10,33,24], [20,50,6]]

#Impresión de un elemento
print(lista2[2] [1])
# Agregar un elemnto 
lista2[0].append(50)
print(lista2)
# Reemplazo de valor
lista2[0][1]=15
print(lista2)
#Eliminar elemento de la lista 
lista2[1].pop(0)
print(lista2)
#Recorrido de elementos 
#Eliminar nro especifico 
num=int(input("Ingresa numero a borrar: "))
for i in range(len(lista2)):
    print(lista2[i])
    for j in range(len(lista2[i]) - 1, -1, -1):
       print(lista2[i][j])
       if (lista2[i][j] == num):
          lista2[i].pop(j)
             
print(lista2)
