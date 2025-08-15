#Definir clase persona
class Persona:

    def inicializar(self):
        nombre=str(input("Ingrese el nombre de la persona: "))
        self.nombre=nombre
        nota=float(input("Ingrese la nota de la persona: "))
        self.nota=nota
        semestre=int(input("Ingrese el nivel: "))
        self.semestre=semestre

Estudiante1=Persona()
Estudiante1.inicializar()

Estudiante2=Persona()
Estudiante2.inicializar()

print(f"El est1 tiene {Estudiante1.nombre} con un nota {Estudiante1.nota} con el nivel {Estudiante1.semestre}")

print(f"El est2 tiene {Estudiante2.nombre} con un nota {Estudiante2.nota} con el nivel {Estudiante2.semestre}")
