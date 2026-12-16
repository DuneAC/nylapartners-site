"""Local preview at http://localhost:8765/ with browser caching switched off. Run: python3 serve.py"""
import functools, http.server, pathlib

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

docs = pathlib.Path(__file__).parent / "docs"
http.server.ThreadingHTTPServer(("127.0.0.1", 8765), functools.partial(Handler, directory=str(docs))).serve_forever()
