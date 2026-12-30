# Clase 27 Funciones lambda y fábrica de funciones en Python
# Lambda es una funcion pequeña y anomina que puede tener muchos argumentos pero solo una expresion

# Sintaxis labda argumentos : expresion

# x = lambda a, b : a + b

# print(x(2,3)) # 5

def mifuncion(n):
    return lambda a: a * n

duplicador = mifuncion(2)
triplicador = mifuncion(3)
quituplicador = mifuncion(5)

print(duplicador(5)) # 10
print(triplicador(5 )) # 15
print(quituplicador(5)) # 25 