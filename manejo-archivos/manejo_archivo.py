# Clase 30: Leer y escribir archivos de texto en Python
# open(nombre, modo)

# R (read) Lectura
# W (Write) Escritura
# x (Crea archivo nuevo)


from pathlib import Path

archivo = Path(__file__).with_name("archivo.txt")

try:
    with open(archivo, "r", encoding="utf-8") as f:
        print(f.readline())
        print(f.readline())
except FileNotFoundError:
    with open(archivo, "x", encoding="utf-8"):
        pass
    print("No se ha encontrado el archivo; se ha creado.")

try:
    with open(archivo, "a", encoding="utf-8") as f:
        f.write("\nHola mundo desde write en el with")

    with open(archivo, "r", encoding="utf-8") as f:
        print(f.read())
except OSError as e:
    print(f"No se pudo usar el archivo: {e}")