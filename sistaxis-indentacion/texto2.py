# Clase 12 Slicing, replace y split para manipular strings en Python
# ind   01234
texto = "Este es un texto"

print(texto[5:-2])

curso = "Este curso es de Javascript"
print(curso.replace("Javascript", "Python"))

textoDividido = texto.split(" ")

print(textoDividido)

# Normalizacion

texto2 = "Este texto tiene MAYUSCULAS y minusculas y necesito encontrar  ciertas palabras"
print("Mayusculas" in texto2.lower())