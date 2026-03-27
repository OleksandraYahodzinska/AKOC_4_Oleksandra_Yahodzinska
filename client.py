import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

data = client.recv(1024).decode()

print("Поточна дата і час від сервера:")
print(data)

client.close()
