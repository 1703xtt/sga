> ### 🛑 IMPORTANTE: PARA VER ESTE ARCHIVO CORRECTAMENTE EN VS CODE PRESIONE: `Ctrl + Shift + V`

# Sistema de Gestión de Alumnos y Calificaciones

Un sistema de consola modular, eficiente y robusto desarrollado en Python 3 utilizando SQLite como motor de persistencia relacional. El sistema permite administrar de forma integral el ciclo de vida de los estudiantes (CRUD completo) y sus respectivas calificaciones mediante una arquitectura limpia y desacoplada.

---

## Características Principales
- Arquitectura Modular: Separación estricta de responsabilidades (Control de base de datos, lógica de alumnos, gestión de notas e interfaz de usuario).
- Persistencia Relacional: Base de datos local SQLite con integridad referencial y eliminación en cascada (ON DELETE CASCADE).
- Validaciones Rigurosas: Control estricto de tipos de datos, rangos biológicos para la edad (6 a 60 años), formato de emails, y consistencia en calificaciones (0.0 a 10.0).
- Interfaz Interactiva Pulida: Menús dinámicos a color gracias a colorama, con un sistema de pausas inteligente que evita que los mensajes de éxito o error desaparezcan de golpe.
- Flexibilidad en Actualizaciones: Sistema de guardado y edición que permite conservar los datos previos presionando simplemente Enter.

---

## Estructura del Proyecto

El sistema se compone de 4 módulos interconectados de forma nativa:

Proyecto
- main.py: Punto de entrada. Orquestador de menús y flujos de usuario.
- conexion.py: Configuración de la base de datos y creación de tablas.
- alumnos.py: Lógica de negocio e interacción para el CRUD de alumnos.
- notas.py: Lógica relacional de calificaciones (Carga, reemplazo y Left Join).

---

## Arquitectura y Funcionamiento Detallado

### 1. Persistencia y Relaciones (conexion.py)
Al iniciar la aplicación, se establece un canal de comunicación directo con el archivo físico instituto.db. Si el archivo no existe, SQLite lo crea en el acto. Se inicializan dos tablas independientes pero fuertemente vinculadas:
- Tabla instituto: Almacena id (Clave primaria, autoincremental), nombre, apellido, edad, curso y email (con restricción de unicidad UNIQUE).
- Tabla notas: Almacena id_alumno (Clave primaria y Clave Foránea apuntando a instituto(id)), junto con los campos decimales fisica, ingles y arte.

ON DELETE CASCADE: Si elimina el registro de un alumno, la base de datos purgará automáticamente todas sus calificaciones asignadas, evitando registros huérfanos.

### 2. Gestión del Alumnado (alumnos.py)
Implementa las operaciones CRUD esenciales mediante un control exhaustivo de errores en consola:
- Create (agregar_alumno): Solicita y valida campos obligatorios. Aplica .capitalize() y .lower() automáticamente. Valida el formato del correo (@ presente y sin espacios). Si el email ya existe, captura el sqlite3.IntegrityError informando la duplicidad de forma segura.
- Read (consultar_alumnos): Permite listar la totalidad de los alumnos guardados o realizar búsquedas exactas indexadas por la columna nombre.
- Update (modificar_alumno_completo): Permite cambiar los datos de forma parcial o total. Muestra el dato actual en pantalla y, si el usuario presiona Enter sin escribir nada, conserva el valor preexistente.
- Delete (eliminar_alumno): Busca al alumno por su ID, muestra sus datos y requiere una confirmación explícita en mayúsculas (S/N) antes de ejecutar la eliminación definitiva.

### 3. Gestión Académica (notas.py)
Maneja las calificaciones numéricas integrando lógica SQL avanzada:
- Carga y Modificación (gestionar_notas): Utiliza la sentencia INSERT OR REPLACE INTO. Esto simplifica el código al resolver en una sola consulta si se deben insertar las notas por primera vez o reescribir un registro existente basándose en la clave primaria id_alumno. Permite conservar notas anteriores presionando Enter.
- Listado Consolidado (listar_alumnos_con_notas): Realiza una consulta LEFT JOIN. Esto asegura que se listen absolutamente todos los alumnos de la institución, tengan o no notas cargadas. Si un alumno no cuenta con registros académicos, el sistema intercepta el valor None de la base de datos y lo inicializa visualmente en 0.0 para una lectura limpia.

### 4. Orquestador de la Interfaz (main.py)
Controla los ciclos repetitivos (while True) de la terminal. Inicializa el soporte de color mediante colorama.init(autoreset=True) para asegurar que los estilos no contaminen las siguientes líneas de comandos. Estructura el menú principal y el submenú de notas de forma limpia, derivando cada acción a su función modular correspondiente.

---

## Instalación y Ejecución

1. Clonar o descargar los 4 archivos del proyecto en la misma carpeta.
2. Asegurarse de tener instalado Python 3.x.
3. Instalar la única dependencia externa necesaria ejecutando en tu terminal: pip install colorama
4. Iniciar la aplicación ejecutando el archivo orquestador: python main.py

---

## Verificación

Aclaración: Algunos sectores del código y del markdown fueron verificados por Gemini.

---

## Licencia
Este proyecto puede ser utilizado, copiado y modificado libremente por cualquier persona a la que le resulte útil, con fines educativos o personales.

---

© somosemvi 2026