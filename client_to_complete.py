import requests
import time
import threading

# RESPUESTAS A LAS PREGUNTAS (resumido y comentado):
# 1) Estructura de datos: ¿Cómo se almacenan los usuarios?
#    - Los datos reales de usuarios están en el servidor (ver `server.py`), en el diccionario
#      `users_db` (almacenamiento en memoria). El cliente no guarda usuarios localmente.
#
# 2) Endpoints disponibles: ¿Qué rutas expone la API?
#    - GET  /api/users/<id>  -> obtener usuario (200 si existe, 404 si no existe)
#    - POST /api/users       -> crear usuario enviando JSON {"name":..., "email":...} (201 si creado)
#    - Estas rutas están definidas en `server.py`.
#
# 3) Comportamiento síncrono: ¿Dónde se simula el procesamiento?
#    - El servidor simula procesamiento bloqueante con `time.sleep(...)` dentro de sus endpoints.
#    - En el cliente, las llamadas `requests.get` y `requests.post` son síncronas: el cliente espera
#      la respuesta HTTP antes de continuar (bloqueo del hilo del cliente).
#
# 4) Respuestas: ¿Qué formato tienen las respuestas exitosas y de error?
#    - Éxito: JSON {"status": "success", "data": <usuario>} con código HTTP 200 o 201.
#    - Error: JSON {"status": "error", "message": "..."} con código HTTP 400 o 404.
#

def get_user_sync(user_id):
    """Función síncrona para obtener un usuario"""
    print(f"📤 Cliente: Solicitando usuario {user_id}...")
    start_time = time.time()
    
    try:
        # ESTA ES LA PARTE SÍNCRONA: el programa espera aquí
        response = requests.get(f'http://localhost:5000/api/users/{user_id}')
        end_time = time.time()
        
        if response.status_code == 200:
            user_data = response.json()
            print(f"✅ Cliente: Recibido usuario {user_id} - {user_data['data']['name']} "
                  f"(Tiempo: {end_time - start_time:.2f}s)")
            return user_data
        else:
            print(f"❌ Cliente: Error obteniendo usuario {user_id} - {response.json()}")
            return None
            
    except requests.exceptions.ConnectionError:
        print(f"💥 Cliente: No se pudo conectar al servidor para usuario {user_id}")
        return None

def create_user_sync(name, email):
    """Función síncrona para crear un usuario"""
    print(f"📤 Cliente: Creando usuario {name}...")
    start_time = time.time()
    
    user_data = {"name": name, "email": email}
    response = requests.post('http://localhost:5000/api/users', json=user_data)
    end_time = time.time()
    
    if response.status_code == 201:
        result = response.json()
        print(f"✅ Cliente: Usuario creado - {result['data']['name']} "
              f"(Tiempo: {end_time - start_time:.2f}s)")
        return result
    else:
        print(f"❌ Cliente: Error creando usuario - {response.json()}")
        return None

def demo_secuencial():
    """Demostración del comportamiento síncrono secuencial"""
    print("\n" + "="*50)
    print("DEMOSTRACIÓN SÍNCRONA SECUENCIAL")
    print("="*50)
    
    start_total = time.time()
    
    # Estas llamadas se ejecutan UNA DESPUÉS DE LA OTRA
    user1 = get_user_sync(1)
    user2 = get_user_sync(2)
    user3 = get_user_sync(3)
    
    end_total = time.time()
    print(f"\n⏰ Tiempo total secuencial: {end_total - start_total:.2f} segundos")

    
    

if __name__ == '__main__':
    # Primero asegúrate de que el servidor esté ejecutándose
    
    # Demostración secuencial
    demo_secuencial()
    
    # Pequeña pausa
    time.sleep(3)
    
    
    
    # Ejemplo de creación de usuario
    print("\n" + "="*50)
    print("CREACIÓN DE USUARIO")
    print("="*50)

    #TAREA 1:
    #En la siguiente linea de codigo crea un nuevo usuario
    nombre = input("Ingrese el nombre del nuevo usuario: ")
    email = input("Ingrese el email del nuevo usuario: ")
    new_user = create_user_sync(nombre, email)

    #TAREA 2:
    # Si el usuario fue creado exitosamente, intenta obtenerlo y muestralo
    if new_user:
        get_user_sync(new_user['data']['id'])
        print(f"Usuario creado: {new_user['data']}")
    else:
        print("No se pudo crear el usuario.")