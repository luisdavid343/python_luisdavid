playlist = {}
playlist['canciones'] = []

def app():
    agregar_playlist = True
    while agregar_playlist: 
        nombre_playlist = input('¿Cómo deseas nombrar a tu playlist?\n')
        if nombre_playlist:
            playlist['nombre'] = nombre_playlist
            agregar_playlist = False
            
            # Ejecutamos el flujo de la aplicación
            agregar_canciones() 
            mostrar_resumen()
            eliminar_canciones()
            mostrar_resumen()

def agregar_canciones():
    # CORREGIDO: Se accede correctamente al valor del diccionario
    print(f"\nAgregando canciones a la playlist: {playlist['nombre']}")
    while True:
        cancion = input('Ingrese el nombre de la canción (o "x" para cerrar): ').strip()
        
        if cancion.lower() == 'x':
            break
        if not cancion:
            print('No puedes agregar un nombre vacío')
            continue
            
        playlist['canciones'].append(cancion)
        print(f'Canción agregada: {cancion}')
        # Se eliminaron los prints repetitivos aquí, para eso está mostrar_resumen()

def eliminar_canciones():
    # CORREGIDO: Se accede correctamente al valor del diccionario
    print(f"\nEliminando canciones de la playlist: {playlist['nombre']}")
    while True:
        cancion_eliminar = input('Ingrese el nombre de la canción a eliminar (o "x" para cerrar): ').strip()
        
        if cancion_eliminar.lower() == 'x':
            break
        if not cancion_eliminar:
             print('No puedes ingresar un nombre vacío')
             continue
             
        # CORREGIDO: Lógica segura para eliminar canciones
        if cancion_eliminar in playlist['canciones']:
            playlist['canciones'].remove(cancion_eliminar)
            print(f'Canción eliminada: {cancion_eliminar}')
        else:
            print(f'Error: La canción "{cancion_eliminar}" no existe en la playlist.')

def mostrar_resumen():
    print(f"\n--- Resumen de la Playlist: {playlist['nombre']} ---")
    if len(playlist['canciones']) == 0:
        print("La playlist está vacía.")
    else:
        for cancion in playlist['canciones']:
            print(f"- {cancion}")

# Iniciar la aplicación
app()