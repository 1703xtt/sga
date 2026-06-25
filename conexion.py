import sqlite3
from colorama import Fore

def conectar_db():
    """Abre y devuelve la conexión con la base de datos."""
    return sqlite3.connect("instituto.db")
#sqlite3.connect("instituto.db"): Abre el archivo instituto.db si ya existe; si no existe, lo crea en ese mismo instante
def crear_base_datos():
    """Crea la base de datos y las dos tablas independientes si no existen."""
    conexion = conectar_db()
    cursor = conexion.cursor()
    try:
        # TABLA 1: Alumnos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS instituto (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                edad INTEGER NOT NULL,
                curso TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        ''')
        
        # TABLA 2: Calificaciones 
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notas (
                id_alumno INTEGER PRIMARY KEY,
                fisica REAL DEFAULT 0,
                ingles REAL DEFAULT 0,
                arte REAL DEFAULT 0,
                FOREIGN KEY (id_alumno) REFERENCES instituto (id) ON DELETE CASCADE
            )
        ''')
        conexion.commit()
    except sqlite3.Error as e:
        print(Fore.RED + f"[-->ERROR<--] Error interno: {e}")
    finally:
        conexion.close()