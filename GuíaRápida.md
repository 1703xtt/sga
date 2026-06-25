> ### 🛑 IMPORTANTE: PARA VER ESTE ARCHIVO CORRECTAMENTE EN VS CODE PRESIONE: `Ctrl + Shift + V`

# Guía Rápida: Simulación del Sistema Paso a Paso

Esta guía proporciona un recorrido práctico y rápido para probar y validar todas las funciones esenciales del Sistema de Gestión de Alumnos y Calificaciones.

---

## Paso 1: Preparación del Entorno

1. Instalación de la Dependencia
   Abra la terminal en Visual Studio Code dentro de la carpeta del proyecto y ejecute:
   pip install colorama

2. Iniciar la Aplicación
   Ejecute el archivo principal para desplegar el menú interactivo:
   python main.py

---

## Paso 2: Simulación del Flujo de Alumnos (CRUD)

1. Agregar un Alumno (Create)
   Seleccione la Opción 1 en el menú principal e ingrese los siguientes datos de prueba simulados:
   - Nombre: Juan
   - Apellido: Perez
   - Edad: 20
   - Curso: Primero
   - Email: juan.perez@email.com
   (Verificación: El sistema formateará el texto con mayúsculas iniciales y notificará el éxito del guardado).

2. Consultar Alumnos (Read)
   Seleccione la Opción 2 para listar todos los registros cargados y verificar en pantalla que el alumno fue guardado de manera correcta en la grilla.

3. Modificar un Alumno (Update)
   Seleccione la Opción 3. Ingrese el ID asignado a Juan. El sistema mostrará los valores actuales. Presione la tecla Enter en los campos que desee conservar intactos y cambie únicamente el curso escribiendo Segundo.

---

## Paso 3: Simulación de Calificaciones y Relaciones

1. Cargar Notas (Insert or Replace)
   Seleccione la Opción 5 para abrir el submenú de notas, y luego elija la Opción 1. Ingrese las calificaciones numéricas para el ID de Juan:
   - Física: 8.5
   - Inglés: 9.0
   - Arte: 7.5

2. Listado Consolidado (Left Join)
   Dentro del submenú de notas, seleccione la Opción 2. El sistema procesará el JOIN relacional. Verá reflejado el nombre de Juan junto con su promedio y notas específicas de forma limpia.

---

## Paso 4: Eliminación y Cascada (ON DELETE CASCADE)

1. Borrado del Alumno (Delete)
   Regrese al menú principal y elija la Opción 4. Ingrese el ID de Juan y confirme la acción ingresando la letra S en mayúscula.
   
2. Verificación de Integridad
   Vuelva a ingresar al listado consolidado de notas (Opción 5 -> Opción 2). Verifique que el registro de Juan y sus calificaciones asociadas se hayan purgado por completo y de forma automática en la base de datos, garantizando la consistencia y evitando registros huérfanos.

---

## Verificación

Aclaración: Algunos sectores del código y del markdown fueron verificados por Gemini.

---

## Licencia
Este proyecto puede ser utilizado, copiado y modificado libremente por cualquier persona a la que le resulte útil, con fines educativos o personales.

---

© somosemvi 2026