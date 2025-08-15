num1=int(input("Ingrese el primer número: "))

num2=int(input("Ingrese el segundo número: "))

if (num1 == num2):
    print("---Debe ingresar numeros diferentes---")
    num1=int(input("Ingrese el primer número: "))
    num2=int(input("Ingrese el segundo número: "))
if (num1 > num2):
    print(f"El numero mayor es {num1}")
else:
    print(f"El numero mayor es {num2}")
