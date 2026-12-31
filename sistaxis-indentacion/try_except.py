# Clase 29 Manejo de errores con try, except y fin…
try:
    numero = 10 / 0
except ZeroDivisionError:
    print("No se puede dividir por cero")


try:
    print(x)
except NameError:
    print("Esta variable no ha sido definida")
finally:
    print("Esto sera ejecutado siendo exitoso o no el bloque")