# Clase 22 Métodos esenciales de listas en Python
# LISTAS: Las listas son ordenadas, modificables y permiten varios duplicados

# Indices:   0            1           2           3
# from turtle import right


# frutas = ["Manzanas", "Naranja", "Mandarina", "Naranja"]
# print(frutas)
# print(type(frutas))

# frutas[1] = "Banana"

# print(frutas[1])
#print(frutas)

# lista = ["Carlos Code", 5, True]
# print(lista)
# print(type(lista))

# print(len(lista))
# print(len(frutas))

# print(frutas[1:])

# if "Manzana" in frutas:
#    print("La manzana esta dentro de las frutas")

# Indices      0        1       2
vehiculos = ["Auto", "Moto", "Avion"]

# Metodo
# Append (agregar un elemento al final de la lista)
vehiculos.append("Barco") # Indice 3
print(vehiculos)

# Insert
vehiculos.insert(1, "Bicicleta")
print(vehiculos)

# Remove
#vehiculos.reserve()
#print(vehiculos)

# Unir listas
coleccion1 = [1,2,3]
coleccion2 = [4,5,6]

coleccion3 = coleccion1 + coleccion2
print(coleccion3)
