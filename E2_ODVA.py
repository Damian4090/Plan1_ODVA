import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Mostrar productos y precios (tuplas anidadas)
# ODVA

# Texto de bienvenida
titulo2 = pyfiglet.figlet_format("INTELAF")
print(titulo2)

# Creamos una tupla de tuplas, cada una con nombre y precio de producto
productos = (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120))

# Mostramos título del listado
print("Lista de productos tecnológicos disponibles:")

# Recorremos la tupla principal con un ciclo
for producto, precio in productos:
    print(f"- {producto}: Q{precio}")

