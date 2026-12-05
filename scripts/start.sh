#!/usr/bin/env bash
set -euo pipefail

PORT="${PORT:-8080}"
mkdir -p /data "${UPLOAD_FOLDER:-/data/uploads}"

if [ -z "${SECRET_KEY:-}" ]; then
  echo "FATAL: SECRET_KEY must be set in production." >&2
  exit 1
fi

if [ "${APP_ENV:-}" = "production" ] && [ "${SECRET_KEY}" = "cuny-clubhub-local-development-key" ]; then
  echo "FATAL: SECRET_KEY must not use the development default." >&2
  exit 1
fi

if [ -z "${TESSERACT_CMD:-}" ] && command -v tesseract >/dev/null 2>&1; then
  export TESSERACT_CMD="$(command -v tesseract)"
fi

echo "Starting CUNY ClubHub on 0.0.0.0:${PORT} (APP_ENV=${APP_ENV:-unset})"
exec waitress-serve --listen="0.0.0.0:${PORT}" wsgi:app
