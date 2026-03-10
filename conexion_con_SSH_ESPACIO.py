import paramiko

def conectar_y_ejecutar(ip, usuario, contraseña, comando):
    print(f"\n[*] Iniciando conexión SSH a {ip}...")
    
    # Preparamos el cliente SSH
    cliente = paramiko.SSHClient()
    
    # Le decimos que acepte la conexión aunque sea la primera vez que vemos este servidor
    cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        # Hacemos la conexión
        cliente.connect(ip, username=usuario, password=contraseña, timeout=5)
        print("[+] Conexión exitosa. Ejecutando comando...\n")
        
        # Mandamos el comando a ejecutar
        entrada, salida, error = cliente.exec_command(comando)
        
        # Leemos lo que nos contestó el servidor
        resultado = salida.read().decode()
        
        print("--- RESULTADO DEL SERVIDOR ---")
        print(resultado)
        print("------------------------------")
        
    except paramiko.AuthenticationException:
        print("[-] Error: Credenciales incorrectas.")
    except Exception as e:
        print(f"[-] Error al conectar: {e}")
        
    finally:
        # Siempre hay que cerrar la puerta al salir
        cliente.close()
        print("[*] Conexión cerrada.")

# --- Ejecución ---
if __name__ == "__main__":
    # Aquí pones los datos de tu servidor (ej. tu Raspberry Pi)
    ip_servidor = "192.168.19.128" # Cambia por la IP a la que te quieras conectar
    user = "msfadmin"                  # Tu usuario de tu IP
    password = "msfadmin"     # Tu contraseña de la IP
    
    # El comando que le vamos a inyectar (ej. 'df -h' sirve para ver el espacio en disco en Linux)
    cmd_a_ejecutar = "df -h" 
    
    conectar_y_ejecutar(ip_servidor, user, password, cmd_a_ejecutar)