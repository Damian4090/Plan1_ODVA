import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Calcular total de salarios con tuplas
# ODVA

# Tupla que contiene los salarios de los empleados
salarios = (5500, 6200, 4800, 7100, 5900)

# Inicializamos la suma total
total = 0

# Recorremos la tupla y usamos cada salario
for salario in salarios:
    total += salario

# Mostramos el total
print("Total de salarios a pagar este mes: Q", total)
