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

# Lista vacia que representa el catalogo del restaurante
catalogo = []

# Mostrar mensaje de bienvenida
print("Bienvenido al Sistema de Catalogo de Biblioteca\n")

# Bucle principal de el sistema
while True:
    # Mostramos las opciones del menú principal
    print("\nSeleccione una opcion:")
    print("📕1. Agregar un Libro")
    print("📙2. Eliminar un libro")
    print("📚3. Mostrar el catalogo de libros actual")
    print("❌4. Salir")

    # Solicitamos al usuario que ingrese su opción
    opcion = input("🔍Ingrese el numero de la opcion deseada: ")

    # Opción 1: Agregar un libro
    if opcion == "1":
        nuevo_libro = input("🔶Ingrese el nombre del libro a agregar: ").strip()
        catalogo.append(nuevo_libro)
        print(f"Libro '{nuevo_libro}' agregado correctamente al catalogo.")

    # Opción 2: Eliminar un libro
    elif opcion == "2":
        eliminar_libro = input("🔶Ingrese el nombre del libro a eliminar: ").strip()
        if eliminar_libro in catalogo:
            catalogo.remove(eliminar_libro)
            print(f"Libro '{eliminar_libro}' eliminado correctamente del catalogo.")
        else:
            print(f"El libro '{eliminar_libro}' no se encuentra en el catalogo.")

    # Opción 3: Mostrar el catalogo actual
    elif opcion == "3":
        if len(catalogo) == 0:
            print("☁El catalogo está vacío. No hay librod registrados.")
        else:
            print("\nCatalogo de la Biblioteca:")
            for idx, producto in enumerate(catalogo , start=1):
                print(f"{idx}. {producto}")

    # Opción 4: Salir del programa
    elif opcion == "4":
        print("🪑Gracias por usar la biblioteca. ¡Hasta pronto!")
        break

    # Si el usuario escribe una opción inválida
    else:
        print("🚫Opción inválida. Por favor ingrese un número del 1 al 4.")

