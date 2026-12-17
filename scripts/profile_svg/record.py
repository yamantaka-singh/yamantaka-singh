"""Record real-time playback of every SVG, loaded as <img> the way GitHub renders it.

Seeking animations by script can hide bugs that only show in natural playback, so this plays the page in
headless Chromium and screenshots it at fixed wall-clock times. Run before every push:

    uv run --with playwright python scripts/profile_svg/record.py [--chromium /path/to/chrome]

Frames land in scripts/profile_svg/.frames/<theme>-<seconds>s.png.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).parent / ".frames"
ROWS = ["hero", "pipeline", "card-unlearn|card-gitglobe", "card-bas|card-argus", "upstream", "method"]
TIMES = (0.6, 1.6, 3.5, 6.5, 13.0)
PAGE_BG = {"dark": "#0d1117", "light": "#ffffff"}


def _page(theme: str) -> str:
    rows = []
    for row in ROWS:
        imgs = "".join(f'<img src="/assets/svg/{n}-{theme}.svg" style="width:{100 / len(row.split("|")) - 1}%">'
                       for n in row.split("|"))
        rows.append(f'<div style="display:flex;gap:1%;margin-bottom:12px">{imgs}</div>')
    return (f'<!DOCTYPE html><body style="margin:0;padding:16px;background:{PAGE_BG[theme]};width:900px">'
            + "".join(rows) + "</body>")


def _serve() -> http.server.ThreadingHTTPServer:
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args) -> None:  # keep the run output readable
            pass

    handler = functools.partial(Quiet, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chromium", help="path to a Chromium binary, if Playwright's own is not installed")
    parser.add_argument("--times", type=float, nargs="+", default=TIMES, help="seconds after load to capture")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    server = _serve()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium) if args.chromium else pw.chromium.launch()
        for theme in PAGE_BG:
            # Tall enough that every image is on screen: Chrome pauses animations in off-screen images.
            page = browser.new_page(viewport={"width": 932, "height": 1900}, color_scheme=theme)
            (OUT / f"{theme}.html").write_text(_page(theme), encoding="utf-8")
            page.goto(f"{base}/scripts/profile_svg/.frames/{theme}.html", wait_until="load")
            started = time.monotonic()
            for t in args.times:
                time.sleep(max(0.0, t - (time.monotonic() - started)))
                page.screenshot(path=str(OUT / f"{theme}-{t:04.1f}s.png"), full_page=True)
            page.close()
        browser.close()
    server.shutdown()
    print(f"frames in {OUT}")


if __name__ == "__main__":
    main()
