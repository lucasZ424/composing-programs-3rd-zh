"""Serve the local reading edition with VitePress clean URLs."""

import argparse
import errno
from functools import partial
from http.client import HTTPConnection, HTTPException
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
from threading import Thread
import webbrowser

HOST = "127.0.0.1"
ROOT = Path(__file__).resolve().parents[2]


class ReadingServer(ThreadingHTTPServer):
    allow_reuse_address = sys.platform != "win32"


class ReadingHandler(SimpleHTTPRequestHandler):
    def translate_path(self, url):
        path = Path(super().translate_path(url))
        clean_page = path.with_suffix(".html") if path.name and not path.suffix else path
        if not path.exists() and clean_page.is_file():
            return str(clean_page)
        return str(path)

    def list_directory(self, path):
        self.send_error(404)
        return None


def open_when_ready(port, url):
    connection = HTTPConnection(HOST, port, timeout=5)
    try:
        connection.request("HEAD", "/")
        with connection.getresponse() as response:
            if response.status == 200 and webbrowser.open(url):
                return
    except (OSError, HTTPException):
        pass
    finally:
        connection.close()
    print(f"Open this address in your browser: {url}", flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--port", type=int, default=5173, help="preferred port, 0 selects a free port")
    cli.add_argument("--no-browser", action="store_true", help="print the address without opening a browser")
    args = cli.parse_args()
    if not 0 <= args.port <= 65535:
        cli.error("--port must be between 0 and 65535")

    site = ROOT / "site"
    if not (site / "index.html").is_file():
        site = ROOT / ".vitepress" / "dist"
    if not (site / "index.html").is_file():
        cli.exit(1, "Production files are missing. Run bun run build in the project, or unpack the complete reading ZIP.\n")

    handler = partial(ReadingHandler, directory=str(site))
    try:
        server = ReadingServer((HOST, args.port), handler)
    except OSError as exc:
        if exc.errno not in (errno.EADDRINUSE, 10048) and getattr(exc, "winerror", None) != 10048:
            raise
        print(f"Port {args.port} is busy. Choosing an available local port.", flush=True)
        server = ReadingServer((HOST, 0), handler)

    with server:
        port = server.server_port
        url = f"http://{HOST}:{port}/"
        print(f"Composing Programs: {url}\nPress Ctrl+C to stop.", flush=True)
        if not args.no_browser:
            Thread(target=open_when_ready, args=(port, url), daemon=True).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nReading server stopped.", flush=True)


if __name__ == "__main__":
    main()
