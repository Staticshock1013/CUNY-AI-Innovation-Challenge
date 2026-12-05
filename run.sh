#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x ".venv/bin/python" ]; then
  python3 -m venv .venv
  .venv/bin/python -m pip install --upgrade pip
  .venv/bin/python -m pip install -r requirements.txt
fi

if [ -z "${TESSERACT_CMD:-}" ] && command -v tesseract >/dev/null 2>&1; then
  export TESSERACT_CMD="$(command -v tesseract)"
fi
if [ -z "${TESSERACT_CMD:-}" ]; then
  echo "Warning: Tesseract OCR was not found, so flyer extraction will be unavailable."
  echo "  macOS: brew install tesseract    Linux: sudo apt install tesseract-ocr"
fi

PORT="${PORT:-5000}"

echo "Starting CUNY ClubHub at http://localhost:${PORT}"
exec .venv/bin/waitress-serve --listen="127.0.0.1:${PORT}" wsgi:app
