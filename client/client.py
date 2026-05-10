import socket
import time
import os

SERVER_HOST = "server"
SERVER_PORT = 9000
SEGMENTS = [
    "segment_000.mp4",
    "segment_001.mp4",
    "segment_002.mp4",
]

BUFFER_SIZE = 4096
OUTPUT_DIR = "received_segments"

os.makedirs(OUTPUT_DIR, exist_ok=True)

for segment in SEGMENTS:
    print(f"🎬 Requesting {segment}", flush=True)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((SERVER_HOST, SERVER_PORT))
        s.sendall(f"GET {segment}\n".encode())

        output_path = os.path.join(OUTPUT_DIR, segment)

        with open(output_path, "wb") as f:
            while True:
                data = s.recv(BUFFER_SIZE)
                if not data:
                    break
                f.write(data)

    print(f"📥 Received {segment}", flush=True)

    # Simulate playback time
    time.sleep(4)
