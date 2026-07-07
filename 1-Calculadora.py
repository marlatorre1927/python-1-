def  pedir_numeros():
    num1 = int(input("Ingrese el primer numero: "))
    num2 = int(input("Ingrese el segundo numero: "))
    return num1, num2

def sumar(a,b):
    return a + b

def multplicar(a, b):
    return a * b

def  dividir(a,b):
    if b==0:
        return"Error no puede dividir x 0"
    else:
        return a / b

def restar(a, b):
    return a - b

def mostrar_menu():
    print("1.Sumar")
    print("2.Multiplicar")
    print("3.Dividir")
    print("4.Restar")
    print("5.Salir")
    print("6.Extra")

while True:
    try:
        mostrar_menu()
        op=int(input("Seleccione una opcion:"))

        if op ==1:
            num1, num2 = pedir_numeros()
            resultado = sumar(num1, num2)
            print(f"el resultado entre {num1} y {num2} es: {resultado}")

        elif op ==2:
            num1, num2 = pedir_numeros()
            resultado = multplicar(num1, num2)
            print(f"el resultado entre {num1} y {num2} es: {resultado}")

        elif op==3:
            num1, num2 = pedir_numeros()
            resultado = dividir(num1, num2)
            print(f"el resultado entre {num1} y {num2} es: {resultado}")

        elif op==4:
            num1, num2= pedir_numeros()
            resultado = restar(num1,num2)
            print(f"el resultado entre {num1} y {num2} es: {resultado}")
        
        elif op==5:
            print("Adios")
            break
        
        elif op==6:
            print("***EASTER EGG DESBLOQUEADO***")
        
        else:
            print("Eleccion invalida")
    
    
    except ValueError:
        print("debe ingresar un numero")