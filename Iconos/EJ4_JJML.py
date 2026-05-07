# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.RED )
from rich.console import Console

console = Console()

# Funcion que genera un correo institucional con formato nombre.apellido@dominio"
def generar_correo(nombre, apellido , dominio):
    # Convierte todo a minuscula y construye el correo
    correo = nombre. lower() + "."+ apellido.lower() + "@" + dominio.lower()
    return correo # Devuelve el correo final

# Solicitamos datos al usuario
nombre = input("📝 Ingrese su nombre: ")
apellido = input("📌 Ingrese su apellido: ")
dominio = input("💼 Ingrese el dominio de la empresa: ")

#Generamos el correo usando la funcion
correo_final = generar_correo(nombre,apellido,dominio)

#Mostramos el correo resultante
print("🪧 Su correo institucional es: ", correo_final)