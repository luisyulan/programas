# Programa que calcula promedio de tres numeros

num1=float(input("Ingrese el primer número: "))

#Validación que el primer numero este de 0 -10 
while ((num1 < 0) or (num1 > 10)):
    print("Debes ingresar un número entre 0 - 10 ")
    num1=float(input("Ingrese el primer número: "))

num2=float(input("Ingrese el segundo número: "))
while ((num2 < 0) or (num2 > 10)):
    print("Debes ingresar un número entre 0 - 10 ")
    num2=float(input("Ingrese el segundo número: "))

num3=float(input("Ingrese el tercer número: "))
while ((num3 < 0) or (num3 > 10)):
    print("Debes ingresar un número entre 0 - 10 ")
    num3=float(input("Ingrese el tercer número: "))
#suma de notas
suma=num1+num2+num3
#Calculo del promedio 
promedio=round((suma/3),2)

#Ejecución de condiciones 

if (promedio >= 7):
    print(f"Felicidades ha aprobado la materia con un promedio de {promedio}")
if((promedio >= 5.45) and (promedio < 7)):
    print(f"Debe rendir supletorio debido a que su promedio es {promedio}")
elif (promedio < 5.45):
    print(f"promedio insuficiente por lo tanto repueba la materia con {promedio}")


