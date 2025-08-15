class Persona:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def mostrar_info(self):
        print(f'Nombre: {self.nombre}, Nota: {self.nota}')
    

# Solicitamos el número de estudiantes
nro = int(input("Ingrese el número de estudiantes del curso: "))

# Lista para almacenar los objetos
lista = []

# Ingreso de datos mediante un bucle
for i in range(nro):
    nombre = input(f"Ingrese el nombre del estudiante {i+1}: ")
    nota = float(input(f"Ingrese la nota de {nombre}: "))
    lista.append(Persona(nombre, nota))

# Mostramos la información de cada estudiante
print("\nLista de estudiantes y sus notas:")

for estudiante in lista:
    estudiante.mostrar_info()

# Mostrar el mejor alumno:
mejor_estudiante = lista[0]

for estudiante in lista:
    if estudiante.nota > mejor_estudiante.nota:
        mejor_estudiante = estudiante

print(f"\nLa mayor nota del curso es {mejor_estudiante.nombre} con una nota de {mejor_estudiante.nota}")
