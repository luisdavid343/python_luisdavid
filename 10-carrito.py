# 1. Definimos nuestro catálogo de productos usando un diccionario
# Cada producto tiene un número como clave, y su nombre y precio como valor.
catalogo = {
    "1": {"nombre": "Kit Pistón Bera", "precio": 25.0},
    "2": {"nombre": "Aceite SKY Lubricantes", "precio": 8.0},
    "3": {"nombre": "Casco de Moto", "precio": 45.0},
    "4": {"nombre": "Bujía NGK", "precio": 4.0},
    "5": {"nombre": "Filtro de Aire", "precio": 3.5}
}

def mostrar_catalogo():
    """Esta función solo se encarga de imprimir los productos disponibles"""
    print("\n--- CATÁLOGO DE PRODUCTOS ---")
    # Recorremos el diccionario para mostrar cada opción
    for clave, producto in catalogo.items():
        print(f"{clave}. {producto['nombre']} - ${producto['precio']}")

def mostrar_factura(nombre, cedula, carrito):
    """Calcula los totales e imprime el recibo final"""
    print("\n" + "="*30)
    print("🛒 FACTURA DE COMPRA 🛒")
    print("="*30)
    print(f"Cliente: {nombre}")
    print(f"Cédula: {cedula}")
    print("-" * 30)
    
    subtotal = 0
    # Recorremos la lista del carrito para sumar los precios
    for item in carrito:
        print(f"- {item['nombre']}: ${item['precio']}")
        subtotal += item['precio']
        
    iva = subtotal * 0.16  # Calculamos el 16% de IVA
    total = subtotal + iva
    
    print("-" * 30)
    # El :.2f sirve para mostrar solo 2 decimales
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"IVA (16%): ${iva:.2f}")
    print(f"TOTAL A PAGAR: ${total:.2f}")
    print("=" * 30)
    print("¡Gracias por su compra!")

def iniciar_carrito():
    """Función principal que controla el flujo del programa"""
    carrito = [] # Creamos una lista vacía para guardar las compras
    
    print("=== BIENVENIDO AL SISTEMA DE VENTAS ===")
    # Solicitamos los datos básicos usando input()
    nombre = input("Por favor, ingrese su nombre: ")
    cedula = input("Ingrese su número de cédula: ")
    
    # Usamos un ciclo 'while' para poder agregar varios productos
    while True:
        mostrar_catalogo()
        opcion = input("\nIngrese el número del producto (o escriba 'q' para facturar): ")
        
        # Si el usuario escribe 'q', rompemos el ciclo con 'break'
        if opcion.lower() == 'q':
            break
            
        # Verificamos si el número ingresado existe en nuestro catálogo
        if opcion in catalogo:
            producto_seleccionado = catalogo[opcion]
            carrito.append(producto_seleccionado) # Agregamos el producto a la lista
            print(f"✅ ¡{producto_seleccionado['nombre']} agregado al carrito!")
        else:
            print("❌ Opción no válida. Intente de nuevo.")
            
    # Cuando el ciclo termina (al presionar 'q'), llamamos a la función de facturar
    mostrar_factura(nombre, cedula, carrito)

# Esta es la línea que arranca todo el programa
iniciar_carrito()