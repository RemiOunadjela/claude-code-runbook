#!/usr/bin/env bash
# Render <folder>/cv.html -> verified one-page <folder>/cv.pdf.
# Usage: ./render.sh <folder-containing-cv.html>   (defaults to current dir)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec uv run --with pypdf python "$HERE/render.py" "${1:-.}"
