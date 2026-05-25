import pyfiglet
from colorama import Fore, Style
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Verificacion de acceso de empleados
# ODVA

# Tupla con los empleados autorizados
empleados = ("Ana", "Carlos", " Luis", "Marta", "Sofía")

# Mensaje de Bienvenida
print("Verificacion de acceso al sistema:)")

# nombre del usuario
nombre = input("Ingrese su nombre:")

# Verificación si el nombre está dentro
if nombre in empleados:
    print("Acceso concedido, Bienvenido", nombre)
else:
    print("Acceso denegado, Usuario no encontrado")