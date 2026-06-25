from colorama import Fore
import sqlite3
# IMPORTANTE: Importamos la función de conexión desde nuestro archivo conexion.py
from conexion import conectar_db

# ******************************************************************** C
def agregar_alumno():                                                # C
# ******************************************************************** C
    """>>>>>>>>>>Registra un nuevo alumno en la tabla instituto con pausas en errores.<<<<<<<<<<"""
    print(Fore.CYAN + "\n***** Registrar Nuevo Alumno *****")
    
    nombre = input("Nombre: ").strip().capitalize()
    apellido = input("Apellido: ").strip().capitalize()
    
    if not nombre or not apellido:
        print(Fore.RED + "[-->ERROR<--] Data incompleta ...")
        input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa el programa para leer el error
        return

    edad = input("Edad: ").strip()
    if not edad.isdigit() or not (6 <= int(edad) <= 60):
        print(Fore.RED + "[-->ERROR<--] Edad: 6 - 60 ...")
        input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa el programa para leer el error
        return

    curso = input("Curso (tipo: 1A): ").strip().upper()
    email = input("Email: ").strip().lower()

    if not curso or "@" not in email or " " in email:
        print(Fore.RED + "[-->ERROR<--] Data incompleta/Formato email inconsistente ...")
        input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa el programa para leer el error
        return

    conexion = conectar_db()
    cursor = conexion.cursor()
    try:
        cursor.execute('''
            INSERT INTO instituto (nombre, apellido, edad, curso, email)
            VALUES (?, ?, ?, ?, ?)
        ''', (nombre, apellido, int(edad), curso, email))
        conexion.commit()
        print(Fore.GREEN + f"[-->CORRECTO<--] Alumno {nombre} {apellido} registrado correctamente ...")
        input(Fore.YELLOW + "Presioná Enter para continuar...")
    except sqlite3.IntegrityError:
        print(Fore.RED + "[-->ERROR<--] email registrado, pruebe nuevamente ...")
        input(Fore.YELLOW + "Presioná Enter para continuar...")
    except sqlite3.Error as e:
        print(Fore.RED + f"[-->ERROR<--] Error interno: {e}")
        input(Fore.YELLOW + "Presioná Enter para continuar...")
    finally:
        conexion.close()

# ******************************************************************** R
def consultar_alumnos():                                             # R
# ******************************************************************** R
    """Permite visualizar la lista de alumnos de la tabla instituto"""
    while True:
        print(Fore.CYAN + "\n***** Consultar Alumnos *****")
        print("1. Mostrar alumnos")
        print("2. Buscar alumno por nombre")
        print("3. Volver al menú principal")
        
        opcion = input("Seleccionar opción: ").strip()

        if opcion == "3":
            break  # Sale del bucle de consultas y vuelve al menú principal

        conexion = conectar_db()
        cursor = conexion.cursor()
        try:
            if opcion == "1":
                cursor.execute("SELECT id, nombre, apellido, edad, curso, email FROM instituto")
                alumnos = cursor.fetchall()
                
                if not alumnos:
                    print(Fore.YELLOW + "[-->INFO<--] No hay alumnos")
                    input(Fore.YELLOW + "Presioná Enter para continuar...")
                    continue

                print(Fore.GREEN + "\n***** Listado de Alumnos *****")
                for x in alumnos:
                    # Corrección: cambiada la variable 'alu[5]' que faltaba por 'x[5]'
                    print(Fore.WHITE + f"ID: {x[0]} | Nombre: {x[1]} {x[2]} | Edad: {x[3]} | Curso: {x[4]} | Email: {x[5]}")
                input(Fore.YELLOW + "\nPresioná Enter para continuar...")
            
            elif opcion == "2":
                nombre_busqueda = input("Nombre a buscar: ").strip().capitalize()
                if not nombre_busqueda:
                    print(Fore.RED + "[-->ERROR<--] Data incompleta")
                    input(Fore.YELLOW + "Presioná Enter para continuar...")
                    continue

                cursor.execute("SELECT id, nombre, apellido, edad, curso, email FROM instituto WHERE nombre = ?", (nombre_busqueda,))
                alumnos = cursor.fetchall()

                if not alumnos:
                    print(Fore.YELLOW + "[-->INFO<--] Sin alumnos")
                    input(Fore.YELLOW + "Presioná Enter para continuar...")
                    continue

                print(Fore.GREEN + "\n***** Resultados de Búsqueda *****")
                for alu in alumnos:
                    print(Fore.WHITE + f"ID: {alu[0]} | Nombre: {alu[1]} {alu[2]} | Edad: {alu[3]} | Curso: {alu[4]} | Email: {alu[5]}")
                input(Fore.YELLOW + "\nPresioná Enter para continuar...")
            
            else:
                print(Fore.RED + "[-->ERROR<--] Opción inválida")
                input(Fore.YELLOW + "Presioná Enter para continuar...")
        except sqlite3.Error as e:
            print(Fore.RED + f"[-->ERROR<--] Error interno: {e}")
            input(Fore.YELLOW + "Presioná Enter para continuar...")
        finally:
            conexion.close()

# ******************************************************************** U
def modificar_alumno_completo():                                     # U
# ******************************************************************** U
    """Modifica los datos personales del alumno"""
    print(Fore.CYAN + "\n***** Modificar Datos Personales *****")
    conexion = conectar_db()
    cursor = conexion.cursor()
    try:
        id_alumno = input("Ingresar el ID del alumno: ").strip()
        if not id_alumno.isdigit():
            print(Fore.RED + "[-->ERROR<--] ID inválido.")
            input(Fore.YELLOW + "Presioná Enter para continuar...")
            return

        cursor.execute("SELECT nombre, apellido, edad, curso, email FROM instituto WHERE id = ?", (id_alumno,))
        alumno = cursor.fetchone()
        
        if not alumno:
            print(Fore.YELLOW + "[-->INFO<--] Alumno no encontrado.")
            input(Fore.YELLOW + "Presioná Enter para continuar...")
            return
        
        print(Fore.WHITE + f"Actual: {alumno[0]} {alumno[1]} | Edad: {alumno[2]} | Curso: {alumno[3]} | Email: {alumno[4]}")
        print(Fore.YELLOW + "\n***** Modificar Datos Personales *****")
        
        nuevo_nombre = input(f"Nombre (o Enter para mantener '{alumno[0]}'): ").strip().capitalize()
        nuevo_apellido = input(f"Apellido (o Enter para mantener '{alumno[1]}'): ").strip().capitalize()
        nueva_edad = input(f"Edad (o Enter para mantener '{alumno[2]}'): ").strip()
        nuevo_curso = input(f"Curso (o Enter para mantener '{alumno[3]}'): ").strip().upper()
        nuevo_email = input(f"Email (o Enter para mantener '{alumno[4]}'): ").strip().lower()

        if not nuevo_nombre: nuevo_nombre = alumno[0]
        if not nuevo_apellido: nuevo_apellido = alumno[1]

        if not nueva_edad:
            nueva_edad_final = alumno[2]
        else:
            if not nueva_edad.isdigit() or not (6 <= int(nueva_edad) <= 60):
                print(Fore.RED + "[-->ERROR<--] Edad inválida.")
                input(Fore.YELLOW + "Presioná Enter para continuar...")
                return
            nueva_edad_final = int(nueva_edad)

        if not nuevo_curso: nuevo_curso = alumno[3]
        if not nuevo_email: nuevo_email = alumno[4]

        cursor.execute('''
            UPDATE instituto 
            SET nombre = ?, apellido = ?, edad = ?, curso = ?, email = ? 
            WHERE id = ?
        ''', (nuevo_nombre, nuevo_apellido, nueva_edad_final, nuevo_curso, nuevo_email, id_alumno))
        
        conexion.commit()
        print(Fore.GREEN + f"[-->CORRECTO<--] Datos actualizados")
        input(Fore.YELLOW + "Presioná Enter para continuar...")
    except sqlite3.Error as e:
        print(Fore.RED + f"[-->ERROR<--] Error interno: {e}")
        input(Fore.YELLOW + "Presioná Enter para continuar...")
    finally:
        conexion.close()
        
# ******************************************************************** D
def eliminar_alumno():                                               # D
# ******************************************************************** D
    """Elimina un registro de la tabla instituto (CASCADE: borra registros asociados)"""
    print(Fore.CYAN + "\n***** Eliminar registro del alumno *****")
    conexion = conectar_db()
    cursor = conexion.cursor()
    try:
        id_alumno = input("Ingresá el ID del registro del alumno que querés eliminar: ").strip()
        if not id_alumno.isdigit():
            print(Fore.RED + "[-->ERROR<--] El ID ingresado es inválido")
            input(Fore.YELLOW + "Presioná Enter para continuar...")
            return

        cursor.execute("SELECT nombre, apellido FROM instituto WHERE id = ?", (id_alumno,))
        alumno = cursor.fetchone()

        if not alumno:
            print(Fore.YELLOW + "[-->INFO<--] ID sin alumno")
            input(Fore.YELLOW + "Presioná Enter para continuar...")
            return

        confirmacion = input(Fore.YELLOW + f"¿Desea borrar data de {alumno[0]} {alumno[1]}? (S/N): ").strip().upper()
        if confirmacion == "S":
            cursor.execute("DELETE FROM instituto WHERE id = ?", (id_alumno,))
            conexion.commit()
            print(Fore.GREEN + "[-->OK<--] Alumno y sus calificaciones eliminados correctamente")
            input(Fore.YELLOW + "Presioná Enter para continuar...")
        else:
            print(Fore.GREEN + "[-->CANCELADO<--] Eliminación cancelada")
            input(Fore.YELLOW + "Presioná Enter para continuar...")
    except sqlite3.Error as e:
        print(Fore.RED + f"[-->ERROR<--] Error interno: {e}")
        input(Fore.YELLOW + "Presioná Enter para continuar...")
    finally:
        conexion.close()