"""Serves the test site on http://localhost:8099. Unknown addresses answer 200 on purpose."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
S = Path(__file__).parent / "site"
MOVED = {"/old-offer": "/summer-offer", "/summer-offer": "/offers", "/offers": "/rental"}
TYPES = {".html": "text/html; charset=utf-8", ".xml": "application/xml", ".txt": "text/plain; charset=utf-8", ".svg": "image/svg+xml"}
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        p = self.path.split("?")[0]
        if p in MOVED:
            self.send_response(302); self.send_header("Location", MOVED[p]); self.end_headers(); return
        name = (p + "index" if p.endswith("/") else p).lstrip("/")
        f = S / name if "." in name else S / f"{name}.html"
        if ".." in name or not f.is_file():
            body, typ = b"<!doctype html><html lang=en><head><title>Larkfield Bikes | Home</title></head><body><h1>Oops</h1><p>We could not find that page.</p></body></html>", TYPES[".html"]
        else:
            body, typ = f.read_bytes(), TYPES[f.suffix]
        self.send_response(200); self.send_header("Content-Type", typ); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass
if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8099), H).serve_forever()
