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

# Funcion que calcula el pago total multiplicando horas x tarifa
def calcular_pago(horas, tarifa):
    total = horas * tarifa #Realizar el calculo
    return total #Devuelve el pago calculado

# Solicitamos cantidad de horas trebajadas
horas = float(input("🖥 Ingrese cantidad de horas trabajadas: "))

# Solicitamos tarifa por hora
tarifa = float(input("💰 Ingrese tarifa por hora: "))

# Llamamos a la funcion para obtener el pago total
pago = calcular_pago(horas, tarifa)

# Mostramos el pago total al usuario
print("💶 El pago total es de: Q", pago)