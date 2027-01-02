# Clase 31 Máquina de café en Python paso a paso
from menu import mostrar_menu
from pedidos import pedir_cafe

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion:")

        if opcion == "1":
            pedir_cafe()
            pass
        elif opcion == "2":
            # ver el historial
            pass
        elif opcion == "3":
            print("\n Muchas gracias por haber tomado nuestros riquisimos cafes")
            break
        else:
            print("Opcion invalida, por favor indique una de las opciones sugeridas")

if __name__ == "__main__":
    main()