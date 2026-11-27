alumnos = { 
    "1": {"nombre": "Dominguez Luis", "Nota": 19.92},
    "2": {"nombre": "Hung Ruby", "Nota": 19.95},
    "3": {"nombre": "Almatar Alessandro", "Nota": 19.90}
} 
               
def mostrar_alumnos():
    print("\n--- LISTA DE ALUMNOS---")

    for numero, datos in alumnos.items():
        print(f"{numero}. {datos['nombre']} -Nota: ${datos['Nota']}")
        
def agregar_alumno():
     print("\n---Agregando nuevo alumno---")
     while True:
            nombre = input('Ingrese el nombre del alumno (o "x" para cerrar): ').strip()
            
            if nombre.lower() == 'x':
                break
            if not nombre:
                print('No puedes agregar un nombre vacío')
                continue
            nota_texto = input('ingrese la nota del alumno: ')
            nota_numero = float(nota_texto)
            nuevo_id = str(len(alumnos) + 1)
            alumnos[nuevo_id] = {"nombre": nombre, "Nota": nota_numero} 
            print(f"✅ Alumno {nombre} agregado con éxito.")

def eliminar_alumnos():
     print("\n--- eliminando ---")
     while True:
         id_eliminar = input('ingrese el id del alumno a eliminar (o "x" para cerrar): ').strip()
         if id_eliminar.lower() == 'x':
            break
         if not id_eliminar:
            print('no puedes ingresar un nombre vacio')
            continue 
         if id_eliminar in alumnos:
            alumno_eliminado = alumnos.pop(id_eliminar)
            print(f'alumno eliminado: {id_eliminar}')
         else:
            print(f'Error: el alumno "{id_eliminar}" no existe en el listado.')

def modificar_notas():
    print("\n=== MODIFICANDO NOTAS ===")
    while True:
        nota_change = input('Ingresa el id del alumno cuya nota vas a cambiar (o "x" para cerrar): ').strip()
        if nota_change.lower() == 'x':
            break
        if not nota_change:
            print('No puedes ingresar un id vacío.')
            continue
        if nota_change in alumnos:
            # Mostramos el nombre actual para guiar al usuario
            nombre_actual = alumnos[nota_change]["nombre"]
            nota_actual = alumnos[nota_change]["Nota"]
            print(f"Alumno encontrado: {nombre_actual} (Nota actual: {nota_actual})")
            
            # Pedimos la nueva nota y la guardamos
            nueva_nota_texto = input('Ingresa la nueva nota: ')
            nueva_nota = float(nueva_nota_texto)
            
            alumnos[nota_change]["Nota"] = nueva_nota
            print(f"✅ ¡Nota actualizada con éxito para {nombre_actual}!")
        else:
            print(f'Error: el ID "{nota_change}" no existe en el listado.')

print("\n===BIENVENIDO DIRECTOR===")

def mostrar_menu():
    menu = True
    while menu:
        print("\n=== MENU DE OPCIONES ===")
        print("1, mostrar lista")
        print("2, agregar nuevo alummo")
        print("3, eliminar alumno de la lista")
        print("4, modificar notas")
        print("5, terminar")
        opcion = input("selecciona una opcion (1-4): ").strip()
        if opcion == "1":
             print("lista de alumnos")
             mostrar_alumnos()
        elif opcion == "2":
             print("agregando nuevo alumno")
             agregar_alumno()
        elif opcion == "3":
             print("eliminando alumno")
             eliminar_alumnos()
        elif opcion == "4":
             print("modificando notas")
             modificar_notas()
        elif opcion == "5":
             print("terminando sesion")     
             menu = False
        else:
             print("opcion no valida")
mostrar_menu()






GEMINI

productos = {
    "1": {"nombre": "happy one", "precio": 40},
    "2": {"nombre": "pechera cat", "precio": 15},
    "3": {"nombre": "perrarina", "precio": 25},
    "4": {"nombre": "bebedero de metal", "precio": 30},
    "5": {"nombre": "bebedero automatico", "precio": 60},
    "6": {"nombre": "rascador gatuno", "precio": 25}
}

def mostrar_inventario():
    print("\n=== INVENTARIO ===")
    for numero, datos in productos.items():
        print(f"{numero}. {datos['nombre']} - Precio: ${datos['precio']}")

def modificar_inventario():
    print("\n=== Modificando inventario ===")
    while True:
        producto_change = input('Introduce el ID del producto a modificar (o "x" para cerrar): ').strip()
        
        if producto_change.lower() == 'x':
            break
        if not producto_change:
            print('❌ Tienes que ingresar un carácter permitido.')
            continue
            
        if producto_change in productos:
            nombre_actual = productos[producto_change]["nombre"]
            precio_actual = productos[producto_change]["precio"]
            print(f"✅ Producto encontrado: {nombre_actual} (Precio actual: ${precio_actual})")
            
            nuevo_precio_texto = input('Ingresa el nuevo precio del producto: ')
            try:
                nuevo_precio = float(nuevo_precio_texto)
                productos[producto_change]["precio"] = nuevo_precio
                print(f"🎉 ¡{nombre_actual} ha sido actualizado con éxito!\n")
            except ValueError:
                print("❌ Error: Debes ingresar un número válido para el precio.")
        else:
            print(f'❌ Error: El ID "{producto_change}" no existe en el listado.')

def eliminar_producto():
    print("\n=== Eliminando producto ===")
    while True:
        id_eliminar = input('Introduce el ID del producto a eliminar (o "x" para cerrar): ').strip()
        
        if id_eliminar.lower() == 'x':
            break
        if not id_eliminar:
            print('❌ Tienes que ingresar un carácter permitido.')
            continue
            
        if id_eliminar in productos:
            # .pop() borra el elemento del diccionario y nos guarda sus datos si queremos usarlos
            producto_eliminado = productos.pop(id_eliminar)
            print(f'🗑️ Producto eliminado: {producto_eliminado["nombre"]}\n')
        else:
            print(f'❌ Error: El ID "{id_eliminar}" no existe en el listado.')

def mostrar_menu():
    menu = True
    while menu:
        print("\n=== Inventario de My Dogi ===")
        print("1. Mostrar inventario")
        print("2. Modificar inventario")
        print("3. Eliminar producto")
        print("4. Terminar sesión")
        
        opcion = input("Elige una opción (1-4): ").strip()
        
        if opcion == "1":
            mostrar_inventario()
        elif opcion == "2":
            modificar_inventario()  
        elif opcion == "3":
            eliminar_producto()  # NUEVA OPCIÓN
        elif opcion == "4":
            print("\nSESION TERMINADA. ¡Hasta luego!") 
            menu = False
        else:
            print("❌ Opción no válida. Por favor, elige un número del 1 al 4.")

# Ejecutar el programa
mostrar_menu()










