from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def index():
    return """
    <!doctype html>
    <html lang="en">
      <head><meta charset="utf-8"><title>flask.local</title></head>
      <body style="font-family: sans-serif; padding: 24px;">
        <h1>flask.local works through Nginx Reverse Proxy</h1>
        <p>External address: <code>http://flask.local:18200/</code></p>
        <p>Status endpoint: <code>/api/status</code></p>
      </body>
    </html>
    """


@app.get("/api/status")
def status():
    return jsonify(
        {
            "app": "flask.local",
            "reverse_proxy": "nginx",
            "gunicorn": True,
            "client_ip": request.headers.get("X-Real-IP", request.remote_addr),
        }
    )


@app.post("/api/echo")
def echo():
    return jsonify({"echo": request.get_data(as_text=True), "via": "nginx"})

