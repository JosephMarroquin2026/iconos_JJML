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

# Funcion para mostrar una lista de tareas asignadas
def mostrar_tareas (t1,t2,t3,t4):
    #Une cada tarea en formato de lista 
    resumen = "Tareas asignadas:\n- "+ t1 + "\n- "+ t2 + "\n- "+ t3 + "\n- "+ t4
    return resumen # Devuelven el resumen completo

# Solicitamos al usuario cuatro tareas
tarea1 = input("Ingresar tarea 1: ")
tarea2 = input("Ingresar tarea 2: ")
tarea3 = input("Ingresar tarea 3: ")
tarea4 = input("Ingresar tarea 4: ")

#Obtenemos el resumen usando la funcion
resultado = mostrar_tareas(tarea1,tarea2,tarea3,tarea4)

#Mostramos las tareas
print("Resumen de tareas: \n" + resultado)