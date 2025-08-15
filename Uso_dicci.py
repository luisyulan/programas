paises={"Ecuador": (18,24, 4, "Español"), "Argentia":(32,23,3, "Español"), "Brasil": (200,26,3, "Portugues")}
#Calcular el mayor de habitantes 
mayor=paises ["Ecuador"][0]
for x in paises:
    if (mayor > paises[x][0]):
        print(f"El mayor habitantes es {mayor}")
    else:
        i=x
print(f"El país de mayor numero de habitantes es {i} con un munero de habitantes {paises[i][0]}")  
#Buscar paises de acuerdo al idioma
buscar=str(input("Ingrese el idioma ha buscar: "))
lista=[]
for x in paises:
    if(paises[x][3] == buscar):
        lista.append(x)
print(lista)
#Funcion para buscar caracteristicas de un pais 
def buscar():
    buscar=str(input("Ingrese el país el cual desea buscar la información: "))
    print(f"El pais seleccionado es {buscar}")
    print(f"El numero de habitantes es {paises[buscar][0]} millones ")
    print(f"El numero de provincias es {paises[buscar][1]}")
    print(f"El numero de regiones  es {paises[buscar][2]}")
    print(f"El idioma hablado en este país es {paises[buscar][3]}")
#Llamado a la funcion 
buscar()

