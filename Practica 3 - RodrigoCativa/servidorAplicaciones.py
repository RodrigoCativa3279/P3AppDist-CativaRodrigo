import socket
import threading

HOST = "localhost"
PUERTO_APP = 12345
PUERTO_PERSISTENCIA = 12346

def enviar_a_persistencia(mensaje):
    """Abre conexion con servidor de persistencia, envia mensaje y devuelve respuesta."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PUERTO_PERSISTENCIA))
        s.send(mensaje.encode())
        respuesta = s.recv(4096).decode()
        return respuesta

def manejar_cliente(conn, addr):
    with conn:
        while True:
            data = conn.recv(1024).decode()
            if not data:
                break

            if data.startswith("GUARDAR"):
                respuesta = enviar_a_persistencia(data)
                conn.send(respuesta.encode())

            elif data == "CONSULTAR":
                respuesta = enviar_a_persistencia("CONSULTAR")
                conn.send(respuesta.encode())

            elif data == "SALIR":
                break

    print(f"ServidorAP | {addr} desconectado")

def servidor_aplicaciones():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PUERTO_APP))
    servidor.listen()
    print("ServidorAp | ecsuchando en puerto 12345")

    while True:
        conn, addr = servidor.accept()
        threading.Thread(target=manejar_cliente, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    servidor_aplicaciones()
