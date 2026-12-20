import socket

HOST = "127.0.0.1"
PORT = 5002

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print("Connected to server. Type 'bye' to stop.")

while True:
    message = input("Client: ")
    client.sendall(message.encode())
    if message.lower() == "bye":
        break
    reply = client.recv(1024).decode()
    print("Server:", reply)
    if reply.lower() == "bye":
        break

client.close()
