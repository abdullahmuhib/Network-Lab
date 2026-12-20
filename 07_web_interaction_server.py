from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs

HTML = """<!doctype html>
<html>
<head><meta charset="utf-8"><title>Python HTTP Interaction</title></head>
<body>
  
  <p>Enter a message and send it to Python:</p>
  <form method="POST" action="/send">
    <input name="message" placeholder="Type something" required>
    <button type="submit">Send to Python</button>
  </form>
</body>
</html>
"""

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode("utf-8"))

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        message = parse_qs(body).get("message", [""])[0]
        print("Message received from webpage:", message)

        response = f"""<!doctype html><html><body>
        <h1>Python received your message!</h1>
        <p>You sent: {message}</p>
        <a href="/">Go back</a></body></html>"""

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(response.encode("utf-8"))

server = HTTPServer(("127.0.0.1", 8002), MyHandler)
print("Open http://127.0.0.1:8002")
try:
    server.serve_forever()
except KeyboardInterrupt:
    server.server_close()
