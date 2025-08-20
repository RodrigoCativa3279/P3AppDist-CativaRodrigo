import socket
import threading
import os

ARCHIVO = "notas.txt"

def guardar_nota(nombre, nota):
    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(f"{nombre};{nota}\n")

def leer_notas():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def manejar_conexion(conn, addr):
    with conn:
        while True:
            data = conn.recv(1024).decode()
            if not data:
                break

            if data.startswith("GUARDAR"):
                _, nombre, nota = data.split(";")
                guardar_nota(nombre, nota)
                conn.send("OK".encode())

            elif data == "CONSULTAR":
                notas = leer_notas()
                respuesta = "\n".join(notas) if notas else "Todavia no se registro nadie"
                conn.send(respuesta.encode())

            elif data == "SALIR":
                break

    print(f"ServidorPER | {addr} desconectado")

def servidor_persistencia():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind(("localhost", 12346))
    servidor.listen()
    print("ServidorPER | escuchando en puerto 12346")

    while True:
        conn, addr = servidor.accept()
        threading.Thread(target=manejar_conexion, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    servidor_persistencia()
