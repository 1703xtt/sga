from colorama import Fore, init
# Importamos las funciones desde los módulos externos 
from conexion import crear_base_datos
from alumnos import agregar_alumno, consultar_alumnos, modificar_alumno_completo, eliminar_alumno
from notas import gestionar_notas, listar_alumnos_con_notas

# Soporte de colores en la terminal --> inicializar COLORAMA
init(autoreset=True) # Evita que el color persista a futuro

def menu_calificaciones():
    """Submenú --> módulo de calificaciones"""
    # Las triples comillas crean texto multilínea (pasan a ser el docstring/explicación de la función)
    while True:
        print(Fore.MAGENTA + "\n***** Gestión de Calificaciones *****")
        print("1. Cargar o Modificar notas")
        print("2. Listado: Alumnos + Notas")
        print("3. Menú Principal")
        
        opcion = input(Fore.CYAN + "Selecciona una opción: ").strip()

        if opcion == "1":
            gestionar_notas()  # Viene de notas.py
        elif opcion == "2":
            listar_alumnos_con_notas()  # Viene de notas.py
        elif opcion == "3":
            break
        else:
            print(Fore.RED + "[ERROR] Opción no válida ...")

def menu():
    """Bucle del menú principal (Módulo Alumnos)."""
    # Llamamos a la función de conexion.py para activar las tablas
    crear_base_datos()

    while True:
        print(Fore.BLUE + "\n***** Gestión de Alumnos *****")
        print("1. Registrar un nuevo alumno")
        print("2. Consultar data de los alumnos")
        print("3. Modificar data de los alumnos")
        print("4. Eliminar registro de un alumno")
        print("5. Calificaciones")
        print("6. Salir")
        
        opcion = input(Fore.CYAN + "Seleccionar una opción: ").strip()

        if opcion == "1":
            agregar_alumno()  # <-- alumnos.py
        elif opcion == "2":
            consultar_alumnos()  # <-- alumnos.py
        elif opcion == "3":
            modificar_alumno_completo()  # <-- alumnos.py
        elif opcion == "4":
            eliminar_alumno()  # <-- alumnos.py
        elif opcion == "5":
            menu_calificaciones()  # Abre Calificaciones
        elif opcion == "6":
            print(Fore.GREEN + "\nclosed system ... Hasta pronto !!!")
            break
        else:
            print(Fore.RED + "[ERROR] Opción no válida. Probar nuevamente.")

if __name__ == "__main__":
    menu()