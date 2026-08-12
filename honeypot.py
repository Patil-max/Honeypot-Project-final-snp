import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 2222

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print("===================================")
print("       PYTHON HONEYPOT")
print("===================================")
print(f"Honeypot running on {HOST}:{PORT}")
print("Waiting for connections...\n")

while True:
    client, address = server.accept()

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = address[0]
    port = address[1]

    client.send(b"SSH Service - Login Required\n")
    data = client.recv(1024).decode(errors="ignore").strip()

    log = f"{time} | IP: {ip} | Port: {port} | Data: {data}\n"

    with open("honeypot.log", "a") as file:
        file.write(log)

    print("[ALERT] Suspicious login attempt!")
    print(f"Time : {time}")
    print(f"IP   : {ip}")
    print(f"Port : {port}")
    print(f"Data : {data}")
    print("-----------------------------------")

    client.send(b"Login failed - Activity logged\n")
    client.close()