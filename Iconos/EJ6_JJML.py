# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.BLUE + titulo + Style.RESET_ALL)
print(Fore.RED)

console = Console()

# Lista vacia que representa el menu del restaurante
menu = []

# Mostrar mensaje de bienvenida
print("Bienvenido al Sistema de Menu de Restaurante\n")

# Bucle principal de el sistema
while True:
    # Mostramos las opciones del menú principal
    print("\nSeleccione una opcion:")
    print("🔪1. Agregar un plato")
    print("🍺2. Eliminar un plato")
    print("🌍3. Mostrar el menú actual")
    print("❌4. Salir")

    # Solicitamos al usuario que ingrese su opción
    opcion = input("🏁Ingrese el numero de la opcion deseada: ").strip()

    # Opción 1: Agregar un plato
    if opcion == "1":
        nuevo_plato = input("🔻Ingrese el nombre del plato a agregar: ").strip()
        menu.append(nuevo_plato)
        print(f"Plato '{nuevo_plato}' agregado correctamente al menu.")

    # Opción 2: Eliminar un plato
    elif opcion == "2":
        eliminar_plato = input("🔻Ingrese el nombre del plato a eliminar: ").strip()
        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f"Plato '{eliminar_plato}' eliminado correctamente del menu.")
        else:
            print(f"El plato '{eliminar_plato}' no se encuentra en el menú.")

    # Opción 3: Mostrar el menú actual
    elif opcion == "3":
        if len(menu) == 0:
            print("🪧El menú está vacío. No hay platos registrados.")
        else:
            print("\nMenú del Restaurante:")
            for idx, producto in enumerate(menu, start=1):
                print(f"{idx}. {producto}")

    # Opción 4: Salir del programa
    elif opcion == "4":
        print("🗿Gracias por usar el sistema. ¡Hasta pronto!")
        break

    # Si el usuario escribe una opción inválida
    else:
        print("🚫Opción inválida. Por favor ingrese un número del 1 al 4.")



