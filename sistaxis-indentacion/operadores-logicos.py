# Clase 17 Operadores lógicos y de comparación en Python
# Operadores de Comparacion

x = 5
y = 3
z = 5

print(x == y) # Si es igual? False
print(x != y) # si es distinto True
print(x > z) # Es mayor a segunda True
print(x < y) # Es menor False
print(x >= z) # Es mayor o igual True
print(x <= y) # Es mayor o igual False

# Operadores logicos

#      True      False
print(x > y and y > z) # False
print(x == y  or y > z) # True

v = True
f = False

print(not(v))
print(not(f))