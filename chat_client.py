import socket
import threading

# Connect to server
HOST = input("Enter server IP address: ")
PORT = 5555
ADDR = (HOST, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

# Receive messages
def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == "USERNAME":
                client.send(username.encode('utf-8'))
            else:
                print(message)
        except:
            print("You have been disconnected from the server.")
            client.close()
            break

# Send messages
def write():
    while True:
        message = f"{username}: {input('')}"
        client.send(message.encode('utf-8'))

username = input("Choose a username: ")

# Start threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()
