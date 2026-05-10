import socket
import json
import time
import os

SERVER_HOST = "server"
SERVER_PORT = 9000
BUFFER_SIZE = 4096

OUTPUT_DIR = "received"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def fetch(path):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((SERVER_HOST, SERVER_PORT))
        s.sendall(f"GET {path}\n".encode())

        data = b""
        while True:
            chunk = s.recv(BUFFER_SIZE)
            if not chunk:
                break
            data += chunk
        return data

# 1️⃣ Fetch manifest
manifest = json.loads(fetch("/manifest").decode())
segment_duration = manifest["segment_duration"]
segments = manifest["segments"]
qualities = manifest["qualities"]

available_qualities = list(qualities.keys())
current_quality = "720p"

print("📄 Manifest loaded", flush=True)

# 2️⃣ Stream loop
for segment in segments:
    path = f"{qualities[current_quality]['path']}/{segment}"
    print(f"🎬 Fetching {segment} at {current_quality}", flush=True)

    start = time.time()
    data = fetch(path)
    elapsed = time.time() - start

    with open(os.path.join(OUTPUT_DIR, segment), "wb") as f:
        f.write(data)

    print(f"⏱️ Downloaded in {elapsed:.2f}s", flush=True)

    # 3️⃣ Adaptation logic
    if elapsed > segment_duration:
        current_quality = "360p"
        print("⬇️ Network slow — switching to 360p", flush=True)
    elif elapsed < segment_duration / 2:
        current_quality = "720p"
        print("⬆️ Network good — switching to 720p", flush=True)

    time.sleep(segment_duration)
