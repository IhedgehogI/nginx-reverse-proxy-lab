from __future__ import annotations

import mimetypes
import socket
import threading
from pathlib import Path

HOST = "0.0.0.0"
PORT = 8080
ROOT = (Path(__file__).resolve().parent / "www").resolve()
FORBIDDEN_SUFFIXES = {".py", ".sh"}


def make_response(status: str, body: bytes, content_type: str = "text/html; charset=utf-8") -> bytes:
    headers = [
        f"HTTP/1.1 {status}",
        "Server: PythonSocketServer/1.0",
        f"Content-Type: {content_type}",
        f"Content-Length: {len(body)}",
        "Connection: close",
        "",
        "",
    ]
    return "\r\n".join(headers).encode("utf-8") + body


def resolve_target(uri: str) -> Path | None:
    path = uri.split("?", 1)[0]
    if path == "/":
        path = "/index.html"
    candidate = (ROOT / path.lstrip("/")).resolve()
    if not str(candidate).startswith(str(ROOT)):
        return None
    return candidate


def handle_client(conn: socket.socket, addr: tuple[str, int]) -> None:
    try:
        raw = conn.recv(8192).decode("utf-8", errors="replace")
        if not raw:
            return
        first_line = raw.splitlines()[0]
        parts = first_line.split()
        if len(parts) != 3:
            conn.sendall(make_response("400 Bad Request", b"<h1>400 Bad Request</h1>"))
            return

        _, uri, _ = parts
        target = resolve_target(uri)
        if target is None:
            conn.sendall(make_response("403 Forbidden", b"<h1>403 Forbidden</h1>"))
            return

        if target.suffix in FORBIDDEN_SUFFIXES:
            conn.sendall(make_response("403 Forbidden", b"<h1>403 Forbidden</h1>"))
            return

        if not target.exists():
            conn.sendall(make_response("404 Not Found", b"<h1>404 Not Found</h1>"))
            return

        body = target.read_bytes()
        mime_type, _ = mimetypes.guess_type(target.name)
        conn.sendall(make_response("200 OK", body, mime_type or "application/octet-stream"))
    finally:
        conn.close()


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(20)
        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            thread.start()


if __name__ == "__main__":
    main()

