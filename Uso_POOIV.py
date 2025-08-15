class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def paga_iva(self):
        return self.sueldo >= 1000

nro = int(input("Ingrese el número de Empleados de la Empresa: "))

empleados = []

for i in range(nro):
    nombre = input(f"Ingrese el nombre del empleado {i+1}: ")
    sueldo = float(input(f"Ingrese el sueldo de {nombre}: "))
    empleados.append(Empleado(nombre, sueldo))
for empleado in empleados:
    if empleado.paga_iva():
        print(f"{empleado.nombre} debe pagar IVA.")
    else:
        print(f"{empleado.nombre} no debe pagar IVA.") 