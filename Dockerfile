# CUNY ClubHub — production image for Railway / Render
FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    APP_ENV=production \
    SMS_PROVIDER=simulated \
    AUTO_SEED=true \
    TRUST_PROXY=true \
    SHOW_DEMO_CREDENTIALS=false \
    PORT=8080

RUN apt-get update \
    && apt-get install -y --no-install-recommends tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --upgrade pip \
    && pip install -r requirements.txt

COPY . .

RUN mkdir -p /data/uploads \
    && chmod +x /app/scripts/start.sh

ENV UPLOAD_FOLDER=/data/uploads \
    DATABASE_URL=sqlite:////data/clubhub.sqlite3 \
    TESSERACT_CMD=/usr/bin/tesseract

EXPOSE 8080

CMD ["/app/scripts/start.sh"]
