# Clase 31 Máquina de café en Python paso a paso
from menu import mostrar_menu

def main():
    while True:
        # Mostrar el menu 
        opcion = input("Selecciona una opcion:")

        if opcion == "1":
            #pedir un cafe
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