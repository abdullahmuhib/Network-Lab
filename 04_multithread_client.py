import socket

HOST = "127.0.0.1"  # For another device, replace with the server PC's LAN IPv4 address.
PORT = 5003

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print(client.recv(1024).decode())

while True:
    message = input("You: ")
    client.sendall(message.encode())
    if message.lower() == "bye":
        break
    print(client.recv(1024).decode())

client.close()
