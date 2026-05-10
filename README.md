# Video Streaming Learning Journey

A hands-on exploration of video streaming concepts, built from first principles using Docker, Python, and raw TCP sockets.

---

## Chapter 1: Full Download over TCP (The Foundation)

### Overview

Before understanding streaming, we must understand what streaming *replaced*: the full download model. This chapter implements a basic 1-to-1 connection between client and server to transfer a complete video file before playback.

**Goal:** Feel why streaming had to be invented by experiencing the limitations of full downloads.

---

### Core Concepts Learned

#### 1. **What is a Video Transfer?**
- A video file is just **bytes stored on disk**
- A download is **ordered byte transfer** over a network connection
- The server program exposes disk resources through a network socket
- The client cannot access the server's disk directly—only through the socket

#### 2. **Why Chunking Matters**

**Memory Safety:**
- Loading a 2GB file entirely into RAM would crash most systems
- Servers must handle multiple clients without memory spikes
- Solution: Read and send in small chunks (e.g., 4KB at a time)

**Network Reality:**
- Networks don't send "everything at once"
- TCP breaks data into packets internally regardless
- Chunking gives us control over the transfer process

**Future Foundation:**
- File chunks → Video segments → Adaptive bitrate chunks
- Chunking is the ancestor of all streaming protocols

#### 3. **TCP Socket Fundamentals**

**`sendall()` behavior:**
- Blocks until every byte is handed to the OS kernel buffer
- Does NOT mean "sent over the internet instantly"
- Safer than `send()` which might only send partial data

**`recv()` returning empty bytes (`b""`):**
- Means the peer has closed the connection cleanly
- Signals "no more bytes will ever arrive"
- This is how we know the transfer is complete

#### 4. **Why Playback Must Wait**

Even with non-blocking I/O or async downloads, playback cannot start early because:

**MP4 Structure Problem:**
- Video players need **metadata** to decode bytes:
  - Container metadata (`moov` atom)
  - Codec information
  - Timestamps and frame index
- In standard MP4 files, this metadata is at the **end of the file**
- Without metadata, the player cannot:
  - Decode the video codec
  - Determine frame order
  - Calculate timing

**Key Insight:** The blocker isn't I/O—it's the lack of structured data needed for decoding.

---

### Implementation Architecture

```
[ Client Container ]  <—— TCP ——>  [ Server Container ]
                                  (video.mp4 lives here)
```

**Characteristics:**
- Raw TCP sockets (no HTTP)
- No streaming capability
- Complete file transfer before playback
- Intentionally primitive to understand fundamentals

---

### Project Structure

```
video-transfer/
├── server/
│   ├── server.py          # TCP server that sends video file
│   ├── video.mp4          # Source video file
│   └── Dockerfile         # Server container config
├── client/
│   ├── client.py          # TCP client that receives video
│   └── Dockerfile         # Client container config
└── docker-compose.yml     # Network orchestration
```

---

### Server Behavior

1. Opens a TCP socket and listens on port 9000
2. Accepts one client connection
3. Reads video file in 4KB chunks from disk
4. Sends each chunk over the socket using `sendall()`
5. Closes connection when complete

**Key Code Pattern:**
```python
with open(VIDEO_PATH, "rb") as video:
    while True:
        data = video.read(BUFFER_SIZE)  # 4KB chunks
        if not data:
            break
        conn.sendall(data)  # Blocks until OS accepts bytes
```

---

### Client Behavior

1. Connects to server IP and port
2. Receives bytes in a loop
3. Writes bytes to local file
4. Closes connection when server signals completion
5. Video can now be played locally

**Key Code Pattern:**
```python
with open(OUTPUT_FILE, "wb") as f:
    while True:
        data = client_socket.recv(BUFFER_SIZE)
        if not data:  # Empty bytes = connection closed
            break
        f.write(data)
```

---

### Docker Networking

**Why Docker?**
- Simulates separate physical machines
- Provides isolated filesystems and network namespaces
- Creates realistic "two machines" environment
- Ensures repeatability

**Service Discovery:**
- Docker creates a private DNS for containers
- Service names become hostnames (e.g., `"server"` resolves to container IP)
- Mirrors production microservices architecture

---

### Running the Project

```bash
# Build and start containers
docker compose up --build

# Copy received video from client container
docker cp video-transfer-client-1:/app/received_video.mp4 .

# Play the video (only works after complete transfer)
```

---

### What This Proves

✅ **Fundamental Truths:**
- Video is just bytes—no magic involved
- Downloads are ordered byte transfers over TCP
- TCP guarantees delivery order, not speed
- Playback requires complete structured data
- Streaming isn't magic—it's engineered solutions to these constraints

---

### Key Takeaways

1. **Servers expose resources:** A server program is a process that exposes disk resources over the network
2. **Chunking is essential:** Memory and network constraints require breaking transfers into manageable pieces
3. **TCP is reliable but simple:** It only moves bytes in order—meaning is layered on top
4. **Metadata matters:** Video formats require structural information before playback can begin
5. **Full downloads are limiting:** Users must wait for complete transfer before any playback

---

### Next Steps

**Chapter 2 Preview: Progressive Download**

We'll attempt to:
- Write the file while downloading
- Try playing it during transfer
- Observe where it breaks
- Fix just enough to make it work

This bridges the gap between full downloads and true streaming.

---

### Mental Model

> Think of full download like mailing a USB stick:
> - Server = person holding the USB
> - Client = person waiting
> - Playback = only possible after USB fully arrives
> 
> No shortcuts. No streaming. Just the foundation.

---

**Status:** ✅ Chapter 1 Complete

*Welcome to the streaming rabbit hole.* 🐇🔥