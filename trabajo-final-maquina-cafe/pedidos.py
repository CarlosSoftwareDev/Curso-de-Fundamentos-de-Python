from pathlib import Path

ARCHIVOS_PEDIDOS = Path(__file__).with_name("pedidos.txt")

def pedir_cafe():
    print("\n Elige el cafe que prefieras: ")
    print("1. Espresso")
    print("2. Cappuccino")
    print("3. Latte")
    print("4. Americano")

    opcion = input("Opcion: ")

    cafes = {
        "1": "Espresso",
        "2": "Cappuccino",
        "3": "Latte",
        "4": "Americano"
    }

    if opcion in cafes:
        cafe_elegido = cafes[opcion]
        print("Has pedido un " + cafe_elegido + ". Preparando tu café")

        with open(ARCHIVOS_PEDIDOS, "a", encoding="utf-8") as archivo:
            archivo.write(cafe_elegido + "\n")
    else: 
        print("Opcion no es valido por favor intente de nuevo")