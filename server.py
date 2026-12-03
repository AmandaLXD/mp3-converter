#!/usr/bin/env python3
"""MP3 Converter - a tiny local app. Turns M4A (or any audio) into MP3 using ffmpeg.
Runs only on your own computer at http://localhost:4747. Nothing is uploaded anywhere."""

import http.server
import shutil
import subprocess
import tempfile
import urllib.parse
import webbrowser
from pathlib import Path

PORT = 4747
HERE = Path(__file__).parent
FFMPEG = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
BITRATES = {"voice": "128k", "music": "192k", "high": "320k"}


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass  # keep the terminal quiet

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = (HERE / "index.html").read_bytes()
            self._send(200, body, "text/html; charset=utf-8")
        else:
            self._send(404, b"Not found", "text/plain")

    def do_POST(self):
        if not self.path.startswith("/convert"):
            return self._send(404, b"Not found", "text/plain")

        query = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        name = query.get("name", ["audio.m4a"])[0]
        bitrate = BITRATES.get(query.get("quality", ["voice"])[0], "128k")
        length = int(self.headers.get("Content-Length", 0))

        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / ("input" + (Path(name).suffix or ".m4a"))
            dst = Path(tmp) / "output.mp3"
            src.write_bytes(self.rfile.read(length))

            result = subprocess.run(
                [FFMPEG, "-y", "-i", str(src), "-vn",
                 "-codec:a", "libmp3lame", "-b:a", bitrate, "-ar", "44100",
                 str(dst)],
                capture_output=True, text=True,
            )
            if result.returncode != 0 or not dst.exists():
                msg = result.stderr.strip().splitlines()[-1:] or ["Unknown error"]
                return self._send(500, msg[0].encode(), "text/plain")

            self._send(200, dst.read_bytes(), "audio/mpeg")

    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    url = f"http://localhost:{PORT}"
    if not Path(FFMPEG).exists():
        print("\n  ffmpeg is not installed, so the converter can't run.")
        print("  See the 'One-time setup' section of the README for how to install it.\n")
        raise SystemExit(1)
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        # Already running in another Terminal window - just open the page.
        print(f"\n  MP3 Converter is already running. Opening {url}\n")
        webbrowser.open(url)
        raise SystemExit
    print(f"\n  MP3 Converter is running at {url}")
    print("  Close this window (or press Ctrl+C) to stop it.\n")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
