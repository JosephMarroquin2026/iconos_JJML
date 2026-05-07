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

# Lista vacia que representa el inventario de la ferreteria
inventario = []

# Mostrar mensaje de bienvenida
print("Bienvenido al Sistema de Inventario de Ferreteria\n")

# Bucle principal de el sistema
while True:
    # Mostramos las opciones del menú principal
    print("\nSeleccione una opcion:")
    print("🧑‍🍳1. Agregar un Producto")
    print("👤2. Eliminar un producto")
    print("📑3. Mostrar el inventario de productos actual")
    print("❌4. Salir")

    # Solicitamos al usuario que ingrese su opción
    opcion = input("#️⃣Ingrese el numero de la opcion deseada: ")

    # Opción 1: Agregar un producto
    if opcion == "1":
        nuevo_producto = input("🔹Ingrese el nombre del producto a agregar: ").strip()
        inventario.append(nuevo_producto)
        print(f"Producto '{nuevo_producto}' agregado correctamente al inventario.")

    # Opción 2: Eliminar un producto
    elif opcion == "2":
        eliminar_producto = input("🔹Ingrese el nombre del producto a eliminar: ").strip()
        if eliminar_producto in inventario:
            inventario.remove(eliminar_producto)
            print(f"Producto '{eliminar_producto}' eliminado correctamente del inventario.")
        else:
            print(f"El producto '{eliminar_producto}' no se encuentra en el inventario.")

    # Opción 3: Mostrar el inventario actual
    elif opcion == "3":
        if len(inventario) == 0:
            print("☁El inventario está vacío.")
        else:
            print("\nInventario actual:")
            for i, producto in enumerate(inventario, start=1):
                print(f"{i}. {producto}")

    # Opción 4: Salir del programa
    elif opcion == "4":
        print("🌝Gracias por usar la Ferreteria. ¡Hasta pronto!")
        break

    # Si el usuario escribe una opción inválida
    else:
        print("🌚Opción inválida. Por favor ingrese un número del 1 al 4.")

