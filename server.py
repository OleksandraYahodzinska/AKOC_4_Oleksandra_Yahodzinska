import socket
from datetime import datetime

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))

server.listen(1)
print("Сервер запущено. Очікування підключення...")

while True:
    conn, addr = server.accept()
    print("Підключився клієнт:", addr)

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn.send(now.encode())
    conn.close()
