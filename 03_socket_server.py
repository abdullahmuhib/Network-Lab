import socket

HOST = "127.0.0.1"
PORT = 5002

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)
print(f"Server is waiting on {HOST}:{PORT}")

conn, addr = server.accept()
print("Connected by:", addr)

while True:
    message = conn.recv(1024).decode()
    if not message or message.lower() == "bye":
        print("Client disconnected.")
        break
    print("Client:", message)
    reply = input("Server: ")
    conn.sendall(reply.encode())
    if reply.lower() == "bye":
        break

conn.close()
server.close()
