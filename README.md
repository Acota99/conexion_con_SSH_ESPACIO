# 🔌 Automatizador de Conexiones SSH (Paramiko)

Un script en Python diseñado para automatizar la conexión y ejecución de comandos en servidores remotos a través del protocolo SSH. Utiliza la librería `paramiko` para gestionar la autenticación y el canal seguro de comunicación.

## 🚀 Características
* **Ejecución Remota:** Permite enviar comandos de terminal (ej. `df -h`, `ifconfig`, `whoami`) a un servidor y recibir la salida (stdout) directamente en tu consola local.
* **Manejo de Excepciones:** Incluye control de errores para detectar fallos de autenticación (credenciales incorrectas) o problemas de conectividad (timeouts).
* **Gestión de Llaves:** Acepta automáticamente nuevas llaves de host (AutoAddPolicy), ideal para entornos de pruebas y laboratorios de rápido despliegue.

## ⚙️ Requisitos
Este script requiere la instalación de la librería `paramiko`. Puedes instalarla fácilmente usando pip:
pip install paramiko

Uso
Abre el archivo conexion_ssh.py.

Modifica las variables de conexión con los datos de tu servidor objetivo:

ip_servidor: La dirección IP del equipo remoto.

user: Tu nombre de usuario.

password: Tu contraseña.

cmd_a_ejecutar: El comando de Linux/Windows que deseas correr remotamente.

Ejecuta el script: python3 conexion_con_SSH_ESPACIO.py