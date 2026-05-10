from __future__ import annotations

import socket
import sys
from urllib.parse import urlparse


def fetch(url: str) -> str:
    parsed = urlparse(url)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 80
    path = parsed.path or "/"
    request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"

    with socket.create_connection((host, port), timeout=5) as sock:
        sock.sendall(request.encode("utf-8"))
        chunks: list[bytes] = []
        while True:
            part = sock.recv(4096)
            if not part:
                break
            chunks.append(part)
    return b"".join(chunks).decode("utf-8", errors="replace")


def main() -> None:
    url = sys.argv[1] if len(sys.argv) > 1 else input("Enter URL: ").strip()
    print(fetch(url))


if __name__ == "__main__":
    main()

