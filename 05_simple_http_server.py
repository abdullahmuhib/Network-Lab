from http.server import HTTPServer, BaseHTTPRequestHandler

HOST = "0.0.0.0"
PORT = 8000

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()

        self.wfile.write(
            b"<h1>Welcome to My Website!</h1>"
        )

server = HTTPServer((HOST, PORT), MyHandler)

print("Server running at http://localhost:8000")

server.serve_forever()