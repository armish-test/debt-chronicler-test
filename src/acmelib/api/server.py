"""HTTP server and request handling."""

import json
from http.server import HTTPServer, BaseHTTPRequestHandler


# FIXME: no input sanitization on query parameters — potential injection vector
def parse_query_params(query_string: str) -> dict:
    params = {}
    for pair in query_string.split("&"):
        key, _, value = pair.partition("=")
        params[key] = value
    return params


# TODO: add rate limiting before we open this to external traffic
class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # HACK: hardcoded CORS header because the middleware isn't working
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'{"status": "ok"}')

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        # TODO: validate request body against schema
        data = json.loads(body)
        self.send_response(201)
        self.end_headers()
        self.wfile.write(json.dumps({"received": True}).encode())


def create_app(host: str = "0.0.0.0", port: int = 8080) -> HTTPServer:
    # XXX: binding to 0.0.0.0 in production is questionable
    return HTTPServer((host, port), RequestHandler)


def health_check() -> dict:
    return {"status": "healthy", "version": "0.3.1"}
