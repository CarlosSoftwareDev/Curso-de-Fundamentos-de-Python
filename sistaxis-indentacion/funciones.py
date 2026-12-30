# Clase 26 Funciones en Python para reutilizar codigo
# Funcion: es un bloque de codigo que solo se ejecuta cuando la llamamos, permite organizar y modularizar el codigo (reutilizacion)

def saludar(nombre, nacionalidad="Colombia"): # Argumentos
    print("Hola", nombre,"de", nacionalidad)

#saludar("Carlos", "El Salvador") # Parametro
#saludar("Maria")
#saludar("Ana")

def sumar(a,b):
    return a + b

resultado = sumar(2,3)
print(resultado)

def sumar(a, b):
    return a + b  # Retorno de valor

def resta(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def division(a, b):
    return a / b

resultados = sumar(10, 2), resta(5, 3), multiplicar(2, 4), division(20, 5)
print("Resultados:", resultados) 

def funcion():
    pass