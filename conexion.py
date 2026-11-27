import mysql.connector
#import pymysql
def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="control_citas_2026",
            port=3306
        )
        print("conexion a la base de datos establecida con exito.")
        return conexion
    except mysql.connector.Error as error:
        print("error al conectar a mysql: {error}")
        return None
    except Exception as error:
        print(f"error inesperado: {error}")
        return None
conexion = conectar_bd()    

    
    