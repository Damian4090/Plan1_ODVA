import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Evaluar asistencia semanal
# ODVA

# Tuplas con los nombres de los empleados presentes por día
lunes = ("Ana", "luis", "Carlos")
Martes = ("Ana", "Sofía", "Luís")
Miercoles = ("Carlos", "Luís", "Marta")
jueves = ("Ana", "Carlos", "Sofía")
Viernes = ("Luís", "Marta", "Sofía")

# Solicitamos al usuario el nombre del empleado a revisar
nombre = input("Ingrese el nombre del empleado para su revision de asistencia: ")
# Contador de días presente
presente = 0
# Verificamos si el empleado estuvo presente cada día
if nombre in lunes:
    presente += 1
if nombre in Martes:
    presente += 1
if nombre in Miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
    if nombre in Viernes:
        presente += 1
# Mostramos cuántos días asistió el empleado
print(f"{nombre} asistió {presente} días esta semana.")
