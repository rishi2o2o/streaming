import socket
import os

HOST = "0.0.0.0"
PORT = 9000
SEGMENT_DIR = "segments"
BUFFER_SIZE = 4096

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()

    print("📡 Segment server listening on", PORT, flush=True)

    while True:
        conn, addr = server_socket.accept()

        with conn:
            request = conn.recv(1024).decode().strip()
            print(f"➡️ Request from {addr}: {request}", flush=True)

            _, segment_name = request.split()
            segment_path = os.path.join(SEGMENT_DIR, segment_name)

            if not os.path.exists(segment_path):
                print("❌ Segment not found", flush=True)
                continue

            with open(segment_path, "rb") as f:
                while True:
                    data = f.read(BUFFER_SIZE)
                    if not data:
                        break
                    conn.sendall(data)

            print(f"✅ Sent {segment_name}", flush=True)
