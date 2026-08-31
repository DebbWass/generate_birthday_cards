#!/usr/bin/env python3
"""Render a local HTML file to a print-ready A4 PDF using headless Chrome/Edge.

Usage:
    python html_to_pdf.py <input.html> <output.pdf> [--wait MS]

No third-party dependencies. Works on Windows, macOS and Linux as long as
Chrome, Chromium or Edge is installed. Backgrounds are always printed, and no
browser header/footer is added, so the page you designed is the page you get.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

CANDIDATES = [
    # Windows
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    # macOS
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]
NAMES = ["google-chrome", "chrome", "chromium", "chromium-browser", "microsoft-edge", "msedge"]


def find_browser():
    env = os.environ.get("CHROME_PATH")
    if env and Path(env).exists():
        return env
    for name in NAMES:
        found = shutil.which(name)
        if found:
            return found
    for path in CANDIDATES:
        if Path(path).exists():
            return path
    return None


def render(html_path: Path, pdf_path: Path, wait_ms: int = 4000) -> None:
    browser = find_browser()
    if not browser:
        sys.exit(
            "No Chrome/Chromium/Edge found. Install one, or set CHROME_PATH to its executable."
        )

    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    url = html_path.resolve().as_uri()

    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-first-run",
        "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw",
        f"--virtual-time-budget={wait_ms}",
        f"--print-to-pdf={pdf_path.resolve()}",
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        sys.exit(
            f"PDF was not produced.\nexit={proc.returncode}\n"
            f"stdout: {proc.stdout[-2000:]}\nstderr: {proc.stderr[-2000:]}"
        )
    print(f"OK  {pdf_path}  ({pdf_path.stat().st_size / 1024:.1f} KB)")


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    wait = 4000
    for a in sys.argv[1:]:
        if a.startswith("--wait"):
            wait = int(a.split("=", 1)[1]) if "=" in a else wait
    render(Path(args[0]), Path(args[1]), wait)


if __name__ == "__main__":
    main()
