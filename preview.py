"""Preview the GitHub Pages site locally: python preview.py."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
import webbrowser


class PreviewHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # Support the repository prefix used by links on GitHub Pages.
        parts = urlsplit(path)
        if parts.path == "/test" or parts.path.startswith("/test/"):
            path = urlunsplit(("", "", parts.path[5:] or "/", parts.query, ""))
        return super().translate_path(path)


def main():
    site = Path(__file__).resolve().parent / "docs"
    if not (site / "index.html").is_file():
        raise SystemExit("Run this script from a complete checkout containing docs/index.html.")
    handler = partial(PreviewHandler, directory=str(site))
    try:
        server = ThreadingHTTPServer(("127.0.0.1", 8090), handler)
    except OSError as exc:
        raise SystemExit(f"Could not open local port 8090: {exc}") from exc
    with server:
        url = "http://localhost:8090/"
        print(f"Serving {url} (Ctrl+C to stop)", flush=True)
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
