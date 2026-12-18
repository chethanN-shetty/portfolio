"""Pure Python static site builder and local preview server (zero JS, zero external deps)."""

from __future__ import annotations

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil

from portfolio.render import render_not_found, render_portfolio

ROOT = Path(__file__).resolve().parent
DIST_DIR = ROOT / "dist"
STATIC_DIR = ROOT / "static"


def build_site(output_dir: Path = DIST_DIR) -> Path:
    """Build static HTML and CSS files into output_dir."""
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    (output_dir / "index.html").write_text(
        render_portfolio(css_href="styles.css", photo_href="profile.jpg"),
        encoding="utf-8",
    )
    (output_dir / "404.html").write_text(render_not_found(css_href="styles.css"), encoding="utf-8")
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")

    for asset_path in STATIC_DIR.iterdir():
        if asset_path.is_file():
            shutil.copy2(asset_path, output_dir / asset_path.name)
    return output_dir


def serve_site(directory: Path = DIST_DIR, host: str = "127.0.0.1", port: int = 8000) -> None:
    """Serve the built portfolio locally using Python's standard library HTTP server."""
    handler = partial(SimpleHTTPRequestHandler, directory=str(directory))
    with ThreadingHTTPServer((host, port), handler) as server:
        print(f"Serving portfolio at http://{host}:{port} (Ctrl+C to stop)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build and preview Chethan N Shetty's Python portfolio.")
    parser.add_argument("--serve", action="store_true", help="Start a local preview server after building.")
    parser.add_argument("--port", type=int, default=8000, help="Port for --serve (default: 8000).")
    args = parser.parse_args()

    out = build_site()
    print(f"Built zero-JS portfolio into {out}")
    if args.serve:
        serve_site(directory=out, port=args.port)


if __name__ == "__main__":
    main()
