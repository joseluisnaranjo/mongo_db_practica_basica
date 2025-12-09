# Laboratorio de MongoDB: Introducción Práctica con Python

Este repositorio contiene un laboratorio práctico diseñado para aprender los fundamentos de MongoDB utilizando Python y el driver `pymongo`. Es ideal para estudiantes y desarrolladores que desean iniciarse en bases de datos NoSQL orientadas a documentos.

## Contenido del Repositorio

*   **`Tutorial MongoDb _ ejemplo.ipynb`**: Cuaderno Jupyter principal que guía paso a paso a través de:
    *   Instalación y configuración de librerías.
    *   Conexión a MongoDB (Local y Atlas).
    *   Creación de bases de datos y colecciones.
    *   Operaciones CRUD (Crear, Leer, Actualizar, Borrar).
    *   Consultas y filtrado de datos.
    *   Ejercicios prácticos (Desafíos).
*   **`mongoDB_ejemplo.py`**: Script auxiliar de Python que facilita la conexión segura a la base de datos, manejando la entrada de credenciales y cadenas de conexión.
*   **`cadena_coneccion_mongo.png`**: Imagen de referencia para localizar la cadena de conexión en MongoDB Atlas.

## Requisitos Previos

Para ejecutar este laboratorio necesitarás:

*   Python 3.x instalado.
*   Jupyter Notebook o Jupyter Lab.
*   Acceso a una instancia de MongoDB:
    *   **Local**: MongoDB Community Server instalado en tu máquina.
    *   **Nube**: Una cuenta en [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) (Gratuita).

## Instalación

1.  Asegúrate de tener Python instalado.
2.  Instala las dependencias necesarias. El notebook incluye una celda para instalar `pymongo` automáticamente, o puedes ejecutar en tu terminal:
    ```bash
    pip install pymongo
    ```

## Cómo Usar

1.  Clona este repositorio o descarga la carpeta `MongoDB`.
2.  Abre el archivo `Tutorial MongoDb _ ejemplo.ipynb` en Jupyter Notebook o Visual Studio Code.
3.  Sigue las instrucciones del cuaderno y ejecuta las celdas de código secuencialmente.
    *   Al llegar a la sección de conexión, el notebook utilizará `mongoDB_ejemplo.py` para solicitar tu URI de conexión y contraseña de forma interactiva.

## Objetivos de Aprendizaje

Al completar este laboratorio, serás capaz de:
*   Conectar aplicaciones Python a MongoDB.
*   Entender la estructura de documentos y colecciones.
*   Manipular datos usando operaciones CRUD.
*   Comprender la flexibilidad (Schema-less) de MongoDB.
