import socket

HOST = "0.0.0.0"
PORT = 9000
VIDEO_PATH = "video.mp4"
BUFFER_SIZE = 4096  # 4 KB chunks

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)

    print("📡 Server listening on port", PORT)
    conn, addr = server_socket.accept()

    with conn:
        print("🔗 Connected by", addr)

        with open(VIDEO_PATH, "rb") as video:
            while True:
                data = video.read(BUFFER_SIZE)
                if not data:
                    break
                conn.sendall(data)

        print("✅ Video fully sent. Closing connection.")

