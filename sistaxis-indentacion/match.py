# Clase 19 Sentencia match en Python 3.10 para control de flujo
dia = 5
match dia:
    case 1:
        print("Hoy es Lunes")
    case 2:
        print("Hoy es Martes")
    case 3:
        print("Hoy es Miercoles")
    case 4:
        print("Hoy es Jueves")
    case 5:
        print("Hoy es Viernes")
    case 6:
            print("Hoy es Sabado")
    case 7:
            print("Hoy es Domingo")
    case _:
          print("No conincide con ninguna de las anteriores opciones")
