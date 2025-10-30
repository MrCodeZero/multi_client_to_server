import socket
import threading

# Server configuration
HOST = socket.gethostbyname(socket.gethostname())  # automatically get local IP
PORT = 5555
ADDR = (HOST, PORT)

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)
server.listen()

clients = []
usernames = []

print(f"Server is running on {HOST}:{PORT} ...")

# Broadcast message to all connected clients
def broadcast(message, sender_socket=None):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                # remove clients that disconnect
                client.close()
                if client in clients:
                    clients.remove(client)

# Handle each client connection
def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            if not message:
                break
            broadcast(message, client)
        except:
            index = clients.index(client)
            clients.remove(client)
            username = usernames[index]
            broadcast(f"{username} left the chat!".encode('utf-8'))
            usernames.remove(username)
            break

# Accept new client connections
def receive_connections():
    while True:
        client, address = server.accept()
        print(f"Connected with {str(address)}")

        client.send("USERNAME".encode('utf-8'))
        username = client.recv(1024).decode('utf-8')
        usernames.append(username)
        clients.append(client)

        print(f"Username of the client is {username}")
        broadcast(f"{username} joined the chat!".encode('utf-8'))
        client.send("Connected to the server!".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive_connections()
