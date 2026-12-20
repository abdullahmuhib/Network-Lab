
from http.server import HTTPServer, BaseHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8001

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

        self.wfile.write(b"""
        <html>
        <head><title>My Local Server</title></head>
        <body>
            <h1>Welcome to My Local Server!</h1>
            <p>My name is ABDULLAH</p>
            <p>Server is running successfully.</p>
        </body>
        </html>
        """)

server = HTTPServer((HOST, PORT), MyHandler)

print("Localhost-only server running at http://127.0.0.1:8001")
print("Press Ctrl+C to stop.")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
    server.server_close()
