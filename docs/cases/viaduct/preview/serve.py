#!/usr/bin/env python3
"""Servidor do preview: "/" serve a página dos 68 planos, o resto vem da raiz do repo.

Suporta Range (206) — sem isso o navegador não consegue arrastar a barra do vídeo
nem pular para um plano.

    python3 docs/cases/viaduct/preview/serve.py [porta]
"""
import http.server
import mimetypes
import os
import posixpath
import re
import socketserver
import sys
import urllib.parse

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
PAGE = "/docs/cases/viaduct/preview/index.html"
CHUNK = 1024 * 256


class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def _local_path(self):
        path = urllib.parse.unquote(self.path.split("?", 1)[0].split("#", 1)[0])
        if path in ("/", "/index.html", "/preview", "/preview/"):
            path = PAGE
        path = posixpath.normpath(path)
        if path.startswith("../") or path.startswith("/.."):
            return None
        fs = os.path.join(ROOT, path.lstrip("/"))
        return fs if os.path.isfile(fs) else None

    def do_GET(self):
        self._serve(head=False)

    def do_HEAD(self):
        self._serve(head=True)

    def _serve(self, head):
        fs = self._local_path()
        if not fs:
            body = b"nao encontrado\n"
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if not head:
                self.wfile.write(body)
            return

        size = os.path.getsize(fs)
        ctype = mimetypes.guess_type(fs)[0] or "application/octet-stream"
        start, end = 0, size - 1
        status = 200

        m = re.match(r"bytes=(\d*)-(\d*)", self.headers.get("Range", "") or "")
        if m and (m.group(1) or m.group(2)):
            if m.group(1):
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else size - 1
            else:                                    # bytes=-N  (últimos N)
                start = max(0, size - int(m.group(2)))
            end = min(end, size - 1)
            if start > end:
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{size}")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            status = 206

        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        if ctype.startswith("text/html"):
            self.send_header("Cache-Control", "no-store, must-revalidate")
        else:
            self.send_header("Cache-Control", "public, max-age=60")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cross-Origin-Resource-Policy", "cross-origin")
        self.send_header("Last-Modified", self.date_time_string(os.path.getmtime(fs)))
        if status == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        if head:
            return

        sent = 0
        with open(fs, "rb") as f:
            f.seek(start)
            left = end - start + 1
            while left > 0:
                chunk = f.read(min(CHUNK, left))
                if not chunk:
                    break
                try:
                    self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    sys.stderr.write("  cliente desconectou em %d/%d bytes\n" % (sent, end - start + 1))
                    return
                left -= len(chunk)
                sent += len(chunk)
        if status == 206:
            sys.stderr.write("  enviado %d bytes (%d-%d)\n" % (sent, start, end))

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    os.chdir(ROOT)
    with Server(("0.0.0.0", PORT), Handler) as httpd:
        print(f"preview em http://0.0.0.0:{PORT}/  (raiz: {ROOT})", flush=True)
        httpd.serve_forever()
