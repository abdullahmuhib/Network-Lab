import socket
import threading

HOST = "0.0.0.0"
PORT = 5003

def handle_client(conn, addr):
    print(f"Connected: {addr}")
    conn.sendall(b"Welcome! You are connected to the threaded server.")
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            message = data.decode()
            print(f"{addr}: {message}")
            if message.lower() == "bye":
                break
            conn.sendall(f"Server received: {message}".encode())
    finally:
        conn.close()
        print(f"Disconnected: {addr}")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()
print(f"Multithread server running on port {PORT}")

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
    thread.start()
    print("Active client threads:", threading.active_count() - 1)
