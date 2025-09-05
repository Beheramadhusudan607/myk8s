from flask import Flask, jsonify, render_template_string
import os, requests

app = Flask(__name__)
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend-svc:3000")

@app.route("/")
def home():
    return render_template_string("""
    <!doctype html><html><head><title>Flask Frontend</title></head>
    <body style="font-family:sans-serif">
      <h1>Flask Frontend</h1>
      <p>Backend URL: {{ backend }}</p>
      <button onclick="fetch('/api/ping').then(r=>r.json()).then(d=>alert(JSON.stringify(d)))">
        Call Backend via /api/ping
      </button>
    </body></html>
    """, backend=BACKEND_URL)

@app.route("/healthz")
def healthz():
    return jsonify(status="ok")

# pass through for /api/* to backend (optional convenience)
@app.route("/api/<path:path>")
def proxy_api(path):
    try:
        r = requests.get(f"{BACKEND_URL}/api/{path}", timeout=3)
        return (r.content, r.status_code, r.headers.items())
    except Exception as e:
        return jsonify(error=str(e)), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
