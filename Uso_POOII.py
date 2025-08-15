class Persona:

    def inicializar(self):
        nombre=str(input("Ingrese el nombre de la persona: "))
        self.nombre=nombre
        nota=float(input("Ingrese la nota de la persona: "))
        self.nota=nota
#Bloque principal 
nro=int(input("Ingrese el numero de estudiantes del curso: "))
suma=0
for x in range(nro):
    variable="Est"+str(x+1)
    variable=Persona()
    variable.inicializar()
    suma=suma+variable.nota
print(suma)
print(f"El promedio del curso es {round((suma/nro),2)}")