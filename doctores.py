from flask import Flask, render_template
from conexion import conectar_bd  
import mysql.connector

app = Flask(__name__)

def leer_registros():
    """Conecta a la bd, lee todos los doctores y devuelve una lista de tuplas"""
    conexion = conectar_bd()
    resultado = []

    if conexion is None:
        print("Error: no se pudo establecer la conexion a la base de datos")
        return resultados
    
    cursor = None
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM doctores")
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
def listar_doctores():
        # 1. Obtener datos de la base de datos
    datos_doctores = leer_registros()
    
        # 2. Renderizar la plantilla HTML pasándole los datos
    return render_template(
        'doctores.html',  # Nombre del archivo dentro de la carpeta templates
        doctores=datos_doctores,
        titulo="Lista de doctores"  # Variables fijas que necesites
    )
    
    # Inicio del servidor ----
if __name__ == '__main__':  # CORREGIDO: Espacio entre 'if' y '__name__'
    # Asegúrate de que tu servidor MySQL (XAMPP/WAMP) esté corriendo.
    app.run(debug=True)    
        

