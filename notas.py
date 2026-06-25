from colorama import Fore
import sqlite3
# Importamos la función de conexión desde nuestro archivo conexion.py
from conexion import conectar_db

def gestionar_notas():
    # Cargar/Modificar notas 
    print(Fore.CYAN + "\n***** Cargar / Modificar Calificaciones *****")
    
    id_alumno = input("Ingresá el ID del alumno: ").strip()
    if not id_alumno.isdigit():
        print(Fore.RED + "[-->ERROR<--] ID inválido ...")
        input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa antes de volver al menú
        return

    conexion = conectar_db()
    cursor = conexion.cursor()
    try:
        # 1. Validamos existencia id_alumno (instituto)
        cursor.execute("SELECT nombre, apellido FROM instituto WHERE id = ?", (id_alumno,))
        alumno = cursor.fetchone()
        
        if not alumno:
            print(Fore.YELLOW + "[-->INFO<--] No existe el alumno ...")
            input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa antes de volver al menú
            return
        
        # 2. Verificamos si tiene notas en la tabla notas
        cursor.execute("SELECT fisica, ingles, arte FROM notas WHERE id_alumno = ?", (id_alumno,))
        notas_actuales = cursor.fetchone()
        
        print(Fore.WHITE + f"Alumno: {alumno[0]} {alumno[1]}")
        if notas_actuales:
            print(Fore.WHITE + f"Notas --> Física: {notas_actuales[0]} | Inglés: {notas_actuales[1]} | Arte: {notas_actuales[2]}")
        else:
            print(Fore.YELLOW + "[-->INFO<--] Sin calificaciones ...")
        
        # 3. Solicitamos los nuevos valores
        print(Fore.YELLOW + "\n--- Ingresá las notas (0.0 a 10.0) o Enter para mantener ---")
        nota_fisica = input("Física: ").strip()
        nota_ingles = input("Inglés: ").strip()
        nota_arte = input("Arte: ").strip()

        # Control de Enter para mantener el valor previo o inicializar en 0.0
        f_final = float(nota_fisica) if nota_fisica else (notas_actuales[0] if notas_actuales else 0.0)
        i_final = float(nota_ingles) if nota_ingles else (notas_actuales[1] if notas_actuales else 0.0)
        a_final = float(nota_arte) if nota_arte else (notas_actuales[2] if notas_actuales else 0.0)

        # Validación de notas
        if not (0 <= f_final <= 10) or not (0 <= i_final <= 10) or not (0 <= a_final <= 10):
            print(Fore.RED + "[-->ERROR<--] Rango de notas 0-10 ...")
            input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa antes de volver al menú
            return

        # 4. Guardamos (insert) o reemplazamos (replace) el registro de notas
        cursor.execute('''
            INSERT OR REPLACE INTO notas (id_alumno, fisica, ingles, arte)
            VALUES (?, ?, ?, ?)
        ''', (id_alumno, f_final, i_final, a_final))
        
        conexion.commit()
        print(Fore.GREEN + f"[OK] Calificaciones guardadas ...")
        input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa tras guardar con OK
    except sqlite3.Error as e:
        print(Fore.RED + f"[-->ERROR<--] Error interno: {e}")
        input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa tras error de base de datos
    finally:
        conexion.close()

def listar_alumnos_con_notas():
    """Left Join: tablas Instituto - Calificaciones"""
    print(Fore.CYAN + "\n***** Listado General de Alumnos y Calificaciones *****")
    
    conexion = conectar_db()
    cursor = conexion.cursor()
    try:
        cursor.execute('''
            SELECT i.id, i.nombre, i.apellido, n.fisica, n.ingles, n.arte
            FROM instituto i
            LEFT JOIN notas n ON i.id = n.id_alumno 
        ''')
        registros = cursor.fetchall()
        
        if not registros:
            print(Fore.YELLOW + "[-->INFO<--] No hay alumnos ...")
            input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa cuando no hay datos
            return

        for x in registros:
            # Si da None porque no tiene notas , mostramos 0.0
            nota_fisica = x[3] if x[3] is not None else 0.0
            nota_ingles = x[4] if x[4] is not None else 0.0
            nota_arte = x[5] if x[5] is not None else 0.0
            
            print(Fore.WHITE + f"ID: {x[0]} | {x[1]} {x[2]} -> Física: {nota_fisica} | Inglés: {nota_ingles} | Arte: {nota_arte}")
        
        input(Fore.YELLOW + "\nPresioná Enter para continuar...") # Pausa al final de mostrar toda la lista
    except sqlite3.Error as e:
        print(Fore.RED + f"[ERROR] Error interno: {e}")
        input(Fore.YELLOW + "Presioná Enter para continuar...") # Pausa tras error en listado
    finally:
        conexion.close()