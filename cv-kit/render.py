#!/usr/bin/env python3
"""Render <folder>/cv.html to a verified ONE-PAGE <folder>/cv.pdf.

Injects style.css (from this template dir) inline and auto-shrinks a single global
--scale knob until the PDF fits on one page. Run via render.sh (handles deps) or:

    uv run --with pypdf python render.py <folder>

The folder must contain cv.html (a standalone HTML CV using the template's classes).
"""
import pathlib
import subprocess
import sys
import tempfile

from pypdf import PdfReader

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HERE = pathlib.Path(__file__).resolve().parent
CSS = (HERE / "style.css").read_text()

MIN_SCALE = 0.85   # below this it gets too small to read — trim content instead
STEP = 0.03


def build(doc: str, scale: float) -> str:
    """Inline the stylesheet + scale override; wins over any <link> already present."""
    inject = f"<style>\n{CSS}\n:root{{--scale:{scale:.2f}}}\n</style>"
    if "</head>" in doc:
        return doc.replace("</head>", inject + "\n</head>", 1)
    return f"<!doctype html><html><head><meta charset='utf-8'>{inject}</head><body>{doc}</body></html>"


def render(doc: str, pdf: pathlib.Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(doc)
        tmp = f.name
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={pdf}", tmp],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
    )
    pathlib.Path(tmp).unlink(missing_ok=True)


def main() -> None:
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    html, pdf = folder / "cv.html", folder / "cv.pdf"
    if not html.exists():
        sys.exit(f"✗ no cv.html in {folder}")
    src = html.read_text()

    scale, n = 1.00, 99
    while scale >= MIN_SCALE - 1e-9:
        render(build(src, scale), pdf)
        n = len(PdfReader(str(pdf)).pages)
        if n <= 1:
            note = "" if scale == 1.00 else f"  (auto-tightened to scale={scale:.2f})"
            print(f"✓ ONE PAGE → {pdf}{note}")
            return
        print(f"… {n} pages at scale={scale:.2f}; tightening")
        scale -= STEP
    sys.exit(
        f"✗ still {n} pages at the readable minimum (scale={MIN_SCALE:.2f}). "
        f"Cut content — drop the weakest entry, merge bullets — then re-run. See INSTRUCTIONS.md."
    )


if __name__ == "__main__":
    main()
