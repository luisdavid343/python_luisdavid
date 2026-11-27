# app .py
# pip install flask
from flask import Flask, render_template
from conexion import conectar_bd  # Importa la función de tu archivo 'conexion.py'
import mysql.connector

app = Flask(__name__)

def leer_registros():
    """Conecta a la BD, lee todos los pacientes y devuelve una lista de tuplas."""
    conexion = conectar_bd()
    resultados = []

    if conexion is None:
        print("Error: No se pudo establecer la conexión a la base de datos.")
        return resultados

    cursor = None
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM pacientes")  # CORREGIDO: "execute" en lugar de "excute"
        resultados = cursor.fetchall()

    except mysql.connector.Error as error:
        print(f"Error al leer los datos en el sistema: {error}")

    finally:
        if cursor is not None:
            cursor.close()
        if conexion.is_connected():
            conexion.close()
            
    return resultados

# -------- Ruta principal de Flask renderizado 
@app.route('/')
def listar_pacientes():
    # 1. Obtener datos de la base de datos
    datos_pacientes = leer_registros()

    # 2. Renderizar la plantilla HTML pasándole los datos
    return render_template(
        'pacientes.html',  # Nombre del archivo dentro de la carpeta templates
        pacientes=datos_pacientes,
        titulo="Lista de pacientes"  # Variables fijas que necesites
    )

# Inicio del servidor ----
if __name__ == '__main__':  # CORREGIDO: Espacio entre 'if' y '__name__'
    # Asegúrate de que tu servidor MySQL (XAMPP/WAMP) esté corriendo.
    app.run(debug=True)