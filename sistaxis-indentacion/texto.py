# Clase 11 Métodos esenciales para strings en Python
print('Hola "Mundo"')

ingles = "I'm Carlos"

multiples = """Hola
Mundo
desde
las
comillas
triples"""

print(ingles)
print(multiples)

palabra = "Murcielago"
print(len(palabra))

texto = "Este curso es de fundamentos de Python"
estaIncluida = "Python" in texto
noEstaIncluida = "Javascript" not in texto

print(noEstaIncluida)

mayuscula = texto.upper()
minuscula = texto.lower()

texto2 = texto.upper()
texto2 = texto.lower()

print(texto2)

espacios = "                    Este es el texto                    "
sinEspacios = espacios.strip()

print(sinEspacios)