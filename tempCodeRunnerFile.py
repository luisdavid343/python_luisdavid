class Alumno:
    def __init__(self, curso, edad, promedio, materia_favorita):
        self.curso = curso
        self.edad = edad 
        self.promedio = promedio
        self.materia_favorita = materia_favorita
        self.presente = False

    def estudiar(self):
        self.presente = True
        print("el alumno se encuentra presente")
    def materia(self):
        if self.presente:
            print("el alumno esta en la seccion.")
        else:
            print("el alumno no esta presente.")   


mi_student = Alumno ("seccion a", 15, 18, "Fisica")
print(mi_student.promedio)

mi_student.estudiar()
mi_student.materia()     



from conexion import conectar_bd
import mysql.connector

def leer_registros(conexion):
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM pacientes")
    resultados = cursor.fetchall()
    for paciente in resultados:
        print(paciente)
    cursor.close() 

def eliminar_paciente(conexion, id_paciente ):
     cursor = conexion.cursor()
     sql = "DELETE FROM pacientes where id_paciente = %s"
     valores = (id_paciente )
     cursor.execute(sql, valores)
     conexion.commit()
     print("tus datos se han eliminado con exito.")
     cursor.close()

conexion = conectar_bd()

if conexion:
    leer_registros(conexion)
    eliminar_paciente(conexion, 24) 
    conexion.close()
        

