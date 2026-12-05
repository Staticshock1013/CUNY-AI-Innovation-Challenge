#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

REQUIRED_MAJOR=3
REQUIRED_MINOR=11

pick_python() {
  local candidate
  for candidate in python3.12 python3.13 python3.11 python3; do
    if command -v "$candidate" >/dev/null 2>&1; then
      if "$candidate" - <<'PY' >/dev/null 2>&1
import sys
raise SystemExit(0 if sys.version_info >= (3, 11) else 1)
PY
      then
        echo "$candidate"
        return 0
      fi
    fi
  done
  return 1
}

if ! PYTHON_BIN="$(pick_python)"; then
  echo "Error: ClubHub requires Python ${REQUIRED_MAJOR}.${REQUIRED_MINOR}+ (3.12 recommended)." >&2
  echo "  macOS: brew install python@3.12" >&2
  echo "  Ubuntu: sudo apt install python3.12 python3.12-venv" >&2
  echo "  Windows: install Python 3.12 from https://www.python.org/downloads/" >&2
  exit 1
fi

echo "Using $($PYTHON_BIN -V)"

if [ ! -x ".venv/bin/python" ]; then
  echo "Creating virtual environment..."
  "$PYTHON_BIN" -m venv .venv
fi

# Ensure the venv itself is new enough before installing or launching.
if ! .venv/bin/python - <<'PY' >/dev/null 2>&1
import sys
raise SystemExit(0 if sys.version_info >= (3, 11) else 1)
PY
then
  echo "Error: .venv was created with an unsupported Python. Remove it and re-run:" >&2
  echo "  rm -rf .venv && ./run.sh" >&2
  exit 1
fi

if ! .venv/bin/python -c "import flask" >/dev/null 2>&1; then
  echo "Installing dependencies..."
  .venv/bin/python -m pip install --upgrade pip
  .venv/bin/python -m pip install -r requirements.txt
fi

# Confirm Waitress is present before launching so a half-installed venv fails loudly.
if ! .venv/bin/python -c "import waitress" >/dev/null 2>&1; then
  echo "Error: Waitress is missing. Reinstall dependencies with:" >&2
  echo "  .venv/bin/python -m pip install -r requirements.txt" >&2
  exit 1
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
