"""Local static server for the physics ecosystem.

Run with:  .venv/bin/python -I project/tools/serve.py [port]
Then open:  http://localhost:8765/

Serves project/web/ so that the relative links between the homepage and the
topic pages resolve.  In addition, /tools/<file> is served from
project/tools/, so that the browser-side QA harness (project/web/_qa/) can
load the checker without needing a second web server.
"""

from __future__ import annotations

import http.server
import os
import socketserver
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
TOOLS = ROOT / "project" / "tools"


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(WEB), **kw)

    def translate_path(self, path):
        """Map /tools/<file> onto project/tools/<file>."""
        clean = path.split("?", 1)[0].split("#", 1)[0]
        if clean.startswith("/tools/"):
            rest = urllib.parse.unquote(clean[len("/tools/"):])
            parts = [p for p in rest.split("/")
                     if p and p not in (os.curdir, os.pardir)
                     and os.path.dirname(p) == ""]
            if parts:
                candidate = TOOLS.joinpath(*parts)
                if candidate.is_file():
                    return str(candidate)
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        if "404" in (fmt % args):
            sys.stderr.write("404 %s\n" % (args[0] if args else "?"))
        else:
            sys.stderr.write("%s\n" % (fmt % args))


def main() -> int:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", port), Handler) as httpd:
        print("serving %s at http://localhost:%d/  (Ctrl-C to stop)" % (WEB, port))
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
