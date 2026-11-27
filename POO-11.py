class Carro:
    def __init__(self, marca, modelo, color, speed): #este es el constructor de la clase
    # es un metodo especial que se ejcuta automaticamente cuando se crea un nuevo objeto
       self.marca = marca
       self.modelo = modelo
       self.color = color
       self.speed = speed
       self.encendido = True

    # es una convencion en python, self represta la instancia del objeto que se esta creando. se utiliza
    def encender(self):
       self.encendido = True
       print("el carro ha encendido.")

    def apagar(self):
       self.encendido = False
       print("el carro se ha apagado.")

    def acelerar(self):
       if self.encendido:
            print("el carro esta acelerando.")
       else:
            print("el carro debe estar encendido parta acelerar.")

    def velocidad(self):
        if self.encendido:
            print("el carro ha llegado a su velocidad maxima.")
        else:
            print("el carro tiene que estar encendido")            


#creamos un objeto (instancia) de la clase carro
mi_carro = Carro ("Toyota", "Corolla", "Blanco", 100)


#acceder a los atributos del objeto

print(mi_carro.marca) # imprime: toyota

#llamar a un metodo del objeto
mi_carro.encender()
mi_carro.acelerar()
mi_carro.velocidad()
mi_carro.apagar()

print(mi_carro.marca)
print(mi_carro.speed)


   

