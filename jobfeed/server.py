"""Run locally with python -m jobfeed.server."""

import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

from .feed import DATA_PATH, load, search

ROOT = DATA_PATH.parent.parent


class JobHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/jobs":
            params = parse_qs(url.query)
            jobs = search(load(), city=params.get("city", [None])[0],
                          role_contains=params.get("q", [None])[0])
            body = json.dumps(jobs).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if url.path in {"/", "/index.html", "/feed.js", "/data/jobs.json"}:
            super().do_GET()
        else:
            self.send_error(404)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), JobHandler) as server:
        print("Job feed: http://127.0.0.1:8000")
        server.serve_forever()

