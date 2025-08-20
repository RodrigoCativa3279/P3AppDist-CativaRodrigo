import socket

HOST = "localhost"
PUERTO_APP = 12345

def cliente():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PUERTO_APP))
        while True:
            opcion = input("1. GUARDAR NOTA\n2. CONSULTAR \n3. SALIR")

            if opcion == "1":
                nombre = input("Alumno: ")
                nota = input("NOTA (Puede ser numerica o conceptual): ")
                s.send(f"GUARDAR;{nombre};{nota}".encode())
                print(s.recv(1024).decode())

            elif opcion == "2":
                s.send("CONSULTAR".encode())
                print("\nNotas registradas:")
                print(s.recv(4096).decode())

            elif opcion == "3":
                s.send("SALIR".encode())
                break

if __name__ == "__main__":
    cliente()
