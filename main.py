def sumar(a, b):
    return a + b
def restar(a, b):
    return a - b
def dividir(a,  b):
    if b == 0:
         raise ZeroDivisionError("No se puede dividir por 0")
    return a / b
def multiplicar(a, b):
    return a * b
def Potencia(a, b):
    return a ** b
def Modulo(a, b):
    if b == 0:
         raise ZeroDivisionError("No se puede dividir por 0")
    return a % b
def Raiz_Cuadrada(a):
    return a ** (1/2)

def menu():
    print("\n=== CALCULADORA ===")
    print("1) SUMAR")
    print("2) RESTAR")
    print("3) multiplicar")
    print("4) dividir")
    print("5) POTENCIA")
    print("6) MODULO")
    print("7) RAIZ CUADRADA")
    print("8) SALIR")
    
def main():
    while True:
        menu()
        opcion = input("Elija una opcion (1-8): ")
        
        match opcion:
            case "1": print("Resultado:", sumar(float(input("a: ")), float(input("b: "))))
            case "2": print("Resultado:", restar(float(input("a: ")), float(input("b: "))))
            case "3": print("Resultado:", multiplicar(float(input("a: ")), float(input("b: "))))
            case "4":
                try:
                    print("Resultado:", dividir(float(input("a: ")), float(input("b: "))))
                except ZeroDivisionError:
                    print("No se puede dividir por 0.")    
            case "5": print("Resultado:", Potencia(float(input("a: ")), float(input("b: "))))
            case "6":
                try:
                    print("Resultado:", Modulo(float(input("a: ")), float(input("b: "))))
                except ZeroDivisionError:
                    print("No se puede dividir por 0.")
                     
            case "7": print("Resultado:", Raiz_Cuadrada(float(input("a: "))))
            case "8":
                print("Adios!")
                break
            case _: print("Ingrese opcion valida!")
            

if __name__ == "__main__":
    main()
    
