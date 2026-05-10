from __future__ import annotations

import socket
import sys


def main() -> None:
    host = sys.argv[1]
    port = int(sys.argv[2])
    path = sys.argv[3]

    request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
    with socket.create_connection((host, port), timeout=5) as sock:
        sock.sendall(request.encode("utf-8"))
        chunks: list[bytes] = []
        while True:
            part = sock.recv(4096)
            if not part:
                break
            chunks.append(part)
    sys.stdout.write(b"".join(chunks).decode("utf-8", errors="replace"))


if __name__ == "__main__":
    main()

