from conexion import conectar_bd
import mysql.connector

def leer_registros(conexion):
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM pacientes")
    resultados = cursor.fetchall()
    for paciente in resultados:
        print(paciente)
    cursor.close() 

def eliminar_paciente(conexion, id_paciente):
    cursor = conexion.cursor()
    sql = "DELETE FROM pacientes WHERE id_paciente = %s"
    valores = (id_paciente,)  # <-- ¡Aquí está la corrección (la coma al final)!
    cursor.execute(sql, valores)
    conexion.commit()
    print("Tus datos se han eliminado con éxito.")
    cursor.close()

conexion = conectar_bd()

if conexion:
    leer_registros(conexion)
    eliminar_paciente(conexion, 21) 
    conexion.close()