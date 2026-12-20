# Run 01_socket_server.py first, then run this client in another terminal.
import socket

HOST = "127.0.0.1"
PORT = 5001

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

client.sendall("Hello from Socket Client!".encode())
reply = client.recv(1024).decode()
print("Server reply:", reply)

client.close()
