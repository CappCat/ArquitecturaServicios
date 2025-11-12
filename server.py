from flask import Flask, jsonify, request  # Flask expone un servidor web WSGI y utilidades para JSON y request
import time  # Se usa para simular esperas (bloqueo) => comportamiento SÍNCRONO

# RESPUESTAS A LAS PREGUNTAS (resumido y comentado):
# 1) Estructura de datos: ¿Cómo se almacenan los usuarios?
#    - En este proyecto los usuarios se almacenan en memoria en el diccionario `users_db`.
#      Cada entrada tiene la forma: {id: {"id": id, "name": name, "email": email}}.
#      No hay persistencia entre ejecuciones; es un almacenamiento volátil (simulación).
#
# 2) Endpoints disponibles: ¿Qué rutas expone la API?
#    - GET  /api/users/<int:user_id>  -> Obtener usuario por id (200 si existe, 404 si no).
#    - POST /api/users                -> Crear nuevo usuario con JSON {"name", "email"} (201 si creado, 400 si faltan campos).
#
# 3) Comportamiento síncrono: ¿Dónde se simula el procesamiento?
#    - En los endpoints se llama a `time.sleep(...)` para simular tiempo de procesamiento/IO.
#      Esto bloquea el hilo que atiende la petición, por lo que el comportamiento ES SÍNCRONO.
#      Ejemplos: `time.sleep(2)` en `get_user` y `time.sleep(1)` en `create_user`.
#    - Además, el cliente que consume la API (client_to_complete.py) hace llamadas síncronas
#      con `requests.get` / `requests.post` y espera la respuesta.
#
# 4) Respuestas: ¿Qué formato tienen las respuestas exitosas y de error?
#    - Respuestas exitosas: JSON con estructura {"status": "success", "data": <objeto_usuario>} y códigos HTTP 200 o 201.
#    - Respuestas de error: JSON con estructura {"status": "error", "message": "..."} y códigos HTTP 400 o 404 según el caso.
#

#Abiud Vera 


# Arquitectura general:
# - Patrón: Cliente-Servidor (este script es el Servidor HTTP; el cliente es quien hace las peticiones REST).
# - Naturaleza: Síncrono (las funciones usan time.sleep y no hay async/await; el hilo se bloquea durante la espera).
# - Capas (multicapa):
#   * Capa de presentación/API: las rutas Flask (endpoints) que reciben HTTP y devuelven JSON.
#   * Capa de aplicación/servicio: la lógica en las funciones de ruta (validaciones, creación de usuario).
#   * Capa de datos: users_db (un diccionario en memoria simulando una base de datos).
# - No es P2P: los clientes no son iguales entre sí ni comparten recursos directamente; todo pasa por el servidor.

app = Flask(__name__)  # Instancia de la aplicación Flask (punto de entrada WSGI). Capa de presentación/API.

# Simulamos una base de datos de usuarios (Capa de datos en memoria; no persistente ni concurrente)
users_db = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
    3: {"id": 3, "name": "Charlie", "email": "charlie@example.com"}
}

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    Endpoint síncrono para obtener información de un usuario.
    - Cliente-Servidor: un cliente envía GET /api/users/{id}; el servidor responde con JSON.
    - Síncrono: usa time.sleep (bloqueante); mientras "duerme", el hilo no atiende otras tareas.
    - Capa de presentación (HTTP/JSON) + capa de aplicación (búsqueda) + consulta en capa de datos (dict).
    """
    print(f"🔵 Servidor: Recibida petición para usuario {user_id}")  # Log a consola (no asíncrono)

    # Simula trabajo bloqueante (E/S, cómputo, llamada a servicio externo). Esto define el carácter SÍNCRONO.
    time.sleep(2)  # 2 segundos de "procesamiento" (bloqueo del hilo actual)

    user = users_db.get(user_id)  # Acceso a la "capa de datos" en memoria
    if user:
        print(f"🟢 Servidor: Enviando respuesta para usuario {user_id}")
        # Respuesta JSON (presentación) con estado 200 (OK)
        return jsonify({"status": "success", "data": user})
    else:
        print(f"🔴 Servidor: Usuario {user_id} no encontrado")
        # Respuesta JSON con estado 404 (recurso no encontrado)
        return jsonify({"status": "error", "message": "User not found"}), 404

@app.route('/api/users', methods=['POST'])
def create_user():
    """
    Endpoint síncrono para crear un usuario.
    - Cliente-Servidor: el cliente envía POST /api/users con JSON en el cuerpo.
    - Síncrono: incluye time.sleep(1) bloqueante.
    - Capas: presentación (validación de request y respuesta JSON), aplicación (reglas de negocio simples),
      datos (inserción en users_db).
    """
    print("🔵 Servidor: Recibida petición para crear usuario")

    # Extracción y validación básica de datos de la petición (presentación + aplicación)
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        # 400: error del cliente (parámetros faltantes)
        return jsonify({"status": "error", "message": "Missing required fields"}), 400

    # Simula trabajo bloqueante (p. ej., escritura en DB real)
    time.sleep(1)

    # Lógica de aplicación: calcular nuevo id y persistir (en memoria)
    new_id = max(users_db.keys()) + 1
    new_user = {
        "id": new_id,
        "name": data['name'],
        "email": data['email']
    }
    users_db[new_id] = new_user  # Capa de datos (in-memory)

    print(f"🟢 Servidor: Usuario {new_id} creado exitosamente")
    # 201: creado correctamente
    return jsonify({"status": "success", "data": new_user}), 201

if __name__ == '__main__':
    # Punto de arranque del servidor de desarrollo de Flask.
    # - host='0.0.0.0': expone en todas las interfaces de red (accesible desde otras máquinas).
    # - port=5000: puerto de escucha.
    # - debug=True: recarga automática y mensajes de depuración (no usar en producción).
    # Naturaleza: sigue siendo SÍNCRONO en el manejo de cada petición en este ejemplo.
    print("🚀 Iniciando servidor síncrono en http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)

# --- Notas adicionales de arquitectura ---
# Asíncrono vs Síncrono:
# * Este código es SÍNCRONO: 'def' normales + time.sleep bloqueante.
# * Para ASÍNCRONO se usaría 'async def' y operaciones no bloqueantes (await), y un servidor ASGI (ej. Uvicorn/Hypercorn).
#   Flask moderno soporta 'async def' parcialmente, pero para I/O real asíncrono es más común Quart/FastAPI con Uvicorn.
#
# P2P (peer-to-peer):
# * No aplica aquí. En P2P no hay servidor central; los nodos son pares que actúan como clientes y servidores entre sí.
#   Este módulo es puramente Cliente-Servidor (HTTP REST centralizado).
#
# Multicapa:
# * Presentación/API: rutas Flask que exponen HTTP/JSON.
# * Aplicación/Servicio: validación, reglas (crear id, elegir códigos HTTP).
# * Datos: users_db como almacenamiento volátil. En producción sería un repositorio/DAO hacia una base de datos real.

