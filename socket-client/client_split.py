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
        data = b""
        while True:
            part = sock.recv(4096)
            if not part:
                break
            data += part

    header_bytes, _, body = data.partition(b"\r\n\r\n")
    print(header_bytes.decode("utf-8", errors="replace"))
    print()
    print(body.decode("utf-8", errors="replace"))


if __name__ == "__main__":
    main()

