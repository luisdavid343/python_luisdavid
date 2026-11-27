productos = {
    "1":{"nombre":"happy one", "precio": 40},
    "2":{"nombre":"pechera cat", "precio": 15},
    "3":{"nombre":"perrarina", "precio": 25},
    "4":{"nombre":"bebedero de metal", "precio": 30},
    "5":{"nombre":"bebedero automatico", "precio": 60},
    "6":{"nombre":"rascador gatuno", "precio": 25}
}

def mostrar_inventario():
    print("n===INVENTARIO===")
    for numero, datos in productos.items():
        print(f"{numero}. {datos['nombre']} precio: ${datos['precio']}")

def modificar_inventario():
    print("n===Modificando inventario===")
    while True:
        producto_change = input('introduce el id del producto a modificar ( o "x" para cerrar): ').strip()
        if producto_change.lower() == 'x':
            break
        if not producto_change:
            print('tienes que ingresar un caracter perimitido')
            continue
        if producto_change in productos:
            nombre_actual = productos [producto_change] ["nombre"]
            precio_actual = productos [producto_change] ["precio"]
            print(f"producto encontrado: {nombre_actual} (precio actual {precio_actual})")
            nuevo_precio_texto= input('ingresa el nuevo precio del producto: ')
            nuevo_precio = float(nuevo_precio_texto)
            productos[producto_change]["precio"] = nuevo_precio
            print(f"{nombre_actual} ha sido actualizado con exito!")
        else:
         print(f'Error: el ID "{producto_change}" no existe en el listado.')

def eliminar_productos():
    print("\n===ELIMINANDO PRODUCTOS===")
    while True:
        id_eliminar = input('ingrese el id del producto a eliminar (o "x" para cerrar): ').strip()
        if id_eliminar.lower()== 'x':
            break
        if not id_eliminar:
            print("no puedes ingresar un id no valido")
            continue
        if id_eliminar in productos:
            producto_eliminado = productos.pop(id_eliminar)
            print(f'producto eliminado del inventario: {producto_eliminado['nombre']}')
        else:
            print(f'{id_eliminar} no encontrado en el inventario')

def agregar_productos():
    while True:
        producto_agregar = input('Ingresa el el id del nuevo producto (o "x" para cerrar): ').strip()
        if producto_agregar.lower() == 'x':
            break
        if not producto_agregar:
            print("no puedes agregar un id vacio")
            continue
        if producto_agregar in productos:
            print(f'el nuevo ID "{producto_agregar}" ya existe')
            continue
        nombre = input('ingresa el nombre del nuevo producto: ').strip()
        if not nombre:
            print(' el nombre no puede estar vacio')
            continue
        precio =input('ingresa el precio: ')
        try:
            precio = float(precio)

            productos[producto_agregar] = {"nombre": nombre, "precio": precio}

            print(f"🎉 ¡Producto '{nombre}' agregado con éxito al inventario!\n")
            
        except ValueError:
            print("❌ Error: Debes ingresar un número válido para el precio.")

def realizar_compra():
    print('\n===REALIZANDO COMPRA===')
    mostrar_inventario()

    while True:
             id_buy = input('introduce el id del productos que deseas meter al carrito: ')
             if not id_buy in productos:
                  print('tienes que agregar un id valido')
                  continue
             if id_buy in productos:
                  print('producto agregado correctamente')
                  continue
             cantidad= input(' introduce la cantidad del producto que vas a llevar: ')
                     
         
            
             
             
            
        


















def mostrar_menu():
    menu = True
    while menu:
        print("n\=== Menu de My Dogi ===")
        print("1, Mostrar inventario")
        print("2, Modificar inventario")
        print("3, Eliminar productos")
        print("4, agregar nuevo producto")
        print("5, terminar sesion")
        opcion = input("elige una opcion (1-5): ").strip()
        if opcion == "1":
            print("mostrando inventario")
            mostrar_inventario()
        elif opcion == "2":
            print("modificando inventrario")
            modificar_inventario()
        elif opcion == "3":
            print("exminando")
            eliminar_productos()
        elif opcion == "4":
            print("agregando nuevo producto")
            agregar_productos()        
        elif opcion == "5":
            print(f"SESION TERMINADA") 
            menu = False
        else:
            print("opcion no valida")    

mostrar_menu()








