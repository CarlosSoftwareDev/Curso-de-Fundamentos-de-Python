# Clase 24: Conjuntos en Python: qué son y cómo usarlos
# Conjunto (set): Coleccion no ordenada de elementos unicos (no se puede acceder por indice)

frutas = {"Manzana", "Naranja", "Mandarina", "Naranja"}
print(frutas)
print(type(frutas))
print(len(frutas))

print("Manzana" in frutas)
print("Pera" not in frutas)


# Agregando
# Add
frutas.add("Pera")
print(frutas)

# Update
frutasTropicales = {"Piña", "Mango"}
frutas.update(frutasTropicales) # Agregar listas, tuplas, conjuntos
print(frutas)


# Eliminatorios
#Remove
frutas.remove("Mango")
print(frutas)
#Discard
frutas.discard("Banana")
print(frutas)
# Pop
frutas.pop() # Elimina aleatorio
print(frutas)

# Clear
frutas.clear()
print(frutas)

# conjuntos = {"Python", 156, True}
# print(conjuntos)
# print(type(conjuntos))

# for item in conjuntos:
#    print(item)

print("---------------------")

a = {"a","b","c"}
b = {"c","d","e"}

c = a.union(b)

print(c)

i = a.intersection(b)

print(i)

d = a.difference(b)

print(d)