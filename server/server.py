import socket
import os
import json

HOST = "0.0.0.0"
PORT = 9000
BUFFER_SIZE = 4096

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print("📡 Streaming server listening on", PORT, flush=True)

    while True:
        conn, addr = server_socket.accept()

        with conn:
            request = conn.recv(1024).decode().strip()
            print(f"➡️ {addr} requested: {request}", flush=True)

            if request == "GET /manifest":
                with open("manifest.json", "rb") as f:
                    conn.sendall(f.read())
                continue

            if request.startswith("GET "):
                path = request.split(" ")[1].lstrip("/")
                if not os.path.exists(path):
                    print("❌ File not found:", path, flush=True)
                    continue

                with open(path, "rb") as f:
                    while True:
                        data = f.read(BUFFER_SIZE)
                        if not data:
                            break
                        conn.sendall(data)

                print(f"✅ Served {path}", flush=True)
