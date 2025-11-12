## ArquitecturaServicios - Servidor REST simple (ejemplo)

Descripción
-----------
Pequeño proyecto de ejemplo que muestra un servidor HTTP REST síncrono usando Flask y
un cliente sincrónico que consume sus endpoints usando `requests`.

Características principales
- Almacenamiento en memoria de usuarios (`users_db` en `server.py`). No hay persistencia.
- Endpoints REST:
  - GET  /api/users/<id>  -> Obtener usuario por id (200 si existe, 404 si no).
  - POST /api/users       -> Crear usuario enviando JSON {"name", "email"} (201 si creado, 400 si faltan campos).
- Comportamiento síncrono: el servidor usa `time.sleep(...)` para simular procesamiento bloqueante.
- Formato de respuestas:
  - Éxito: {"status": "success", "data": <objeto_usuario>} (códigos 200/201)
  - Error: {"status": "error", "message": "..."} (códigos 400/404)

Requisitos
----------
- Python 3.8+ (recomendado)
- Paquetes: Flask, requests

Instalación rápida (Windows PowerShell)
-------------------------------------
1. (Opcional) Crear y activar un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```powershell
pip install flask requests
```

Ejecutar el servidor
--------------------
En una terminal PowerShell, ejecutar:

```powershell
python server.py
```

El servidor arrancará en `http://localhost:5000` y expondrá los endpoints descritos arriba.

Ejecutar el cliente de demostración
----------------------------------
En otra terminal (mientras el servidor está corriendo):

```powershell
python client_to_complete.py
```

El cliente hará peticiones síncronas al servidor y mostrará en consola los tiempos y respuestas.

Notas de arquitectura
---------------------
- Este proyecto es un ejemplo educativo: no está pensado para producción.
- Para un comportamiento no bloqueante en producción conviene usar un stack ASGI (por ejemplo FastAPI + Uvicorn)
  y persistencia real (base de datos).

Contacto
--------
Código y trabajo por Abiud Vera (comentarios inline en los scripts).
