import socket
import time
import os

SERVER_HOST = "server"
SERVER_PORT = 9000
OUTPUT_FILE = "received_video.mp4"
BUFFER_SIZE = 4096

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((SERVER_HOST, SERVER_PORT))
    print("🔌 Connected to server")

    with open(OUTPUT_FILE, "wb") as f:
        while True:
            data = client_socket.recv(BUFFER_SIZE)
            if not data:
                break

            f.write(data)
            f.flush()            # force write to disk
            os.fsync(f.fileno()) # make bytes visible immediately

            size = os.path.getsize(OUTPUT_FILE)
            print(f"📥 Downloaded {size} bytes", flush=True)

            time.sleep(0.05)  # slow it down so you can observe

    print("✅ Download finished")
