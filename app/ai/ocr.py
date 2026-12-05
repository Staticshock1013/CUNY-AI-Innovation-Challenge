from __future__ import annotations

import io
import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

import pymupdf
import pytesseract
from dateutil import parser as date_parser
from PIL import Image, ImageOps
from pytesseract import Output


class ExtractionError(RuntimeError):
    pass


CATEGORY_KEYWORDS = {
    "Technology": ["hackathon", "coding", "programming", "software", "computer", "tech", "developer"],
    "AI/ML": [" ai ", "artificial intelligence", "machine learning", "data science", "model", "neural"],
    "Business": ["finance", "market", "invest", "trading", "business", "entrepreneur"],
    "Arts": ["photo", "art", "design", "creative", "gallery", "music"],
    "Culture": ["debate", "culture", "speaking", "language", "history"],
    "Health": ["wellness", "health", "fitness", "mindfulness", "nutrition"],
    "Service": ["volunteer", "service", "environment", "sustainability", "climate", "community"],
    "Gaming": ["gaming", "esports", "game"],
}

MONTHS = (
    "January|February|March|April|May|June|July|August|September|October|November|December|"
    "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec"
)
DATE_PATTERNS = [
    rf"\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*,?\s+(?:{MONTHS})\s+\d{{1,2}}(?:,?\s+\d{{4}})?\b",
    rf"\b(?:{MONTHS})\s+\d{{1,2}}(?:,?\s+\d{{4}})?\b",
    r"\b\d{1,2}/\d{1,2}/\d{2,4}\b",
    r"\b\d{4}-\d{2}-\d{2}\b",
]
TIME_RANGE_RE = re.compile(
    r"(\d{1,2}(?::\d{2})?\s*(?:a\.?m\.?|p\.?m\.?)?)\s*(?:-|–|—|to)\s*"
    r"(\d{1,2}(?::\d{2})?\s*(?:a\.?m\.?|p\.?m\.?)?)",
    re.IGNORECASE,
)
SINGLE_TIME_RE = re.compile(r"\b\d{1,2}(?::\d{2})?\s*(?:a\.?m\.?|p\.?m\.?)\b", re.IGNORECASE)
LOCATION_HINTS = re.compile(
    r"\b(room|rm\.?|hall|building|center|centre|library|floor|campus|auditorium|theater|theatre|lobby)\b",
    re.IGNORECASE,
)
LOCATION_LABEL_RE = re.compile(r"\b(?:location|where|venue|place)\s*[:\-]\s*", re.IGNORECASE)


def validate_upload(filename: str, data: bytes) -> str:
    suffix = Path(filename or "").suffix.lower().lstrip(".")
    if suffix not in {"png", "jpg", "jpeg", "webp", "pdf"}:
        raise ExtractionError("Upload a PNG, JPG, WEBP, or PDF file.")
    if data.startswith(b"%PDF") and suffix == "pdf":
        return "pdf"
    if data.startswith(b"\x89PNG\r\n\x1a\n") and suffix == "png":
        return "png"
    if data.startswith(b"\xff\xd8\xff") and suffix in {"jpg", "jpeg"}:
        return "jpeg"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP" and suffix == "webp":
        return "webp"
    raise ExtractionError("The file contents do not match a supported image or PDF format.")


def _configure_tesseract(tesseract_cmd: Optional[str]) -> None:
    if tesseract_cmd:
        pytesseract.pytesseract.tesseract_cmd = tesseract_cmd


def _load_image(data: bytes, kind: str) -> Image.Image:
    if kind == "pdf":
        with pymupdf.open(stream=data, filetype="pdf") as document:
            if document.page_count == 0:
                raise ExtractionError("The PDF has no pages.")
            page = document.load_page(0)
            pixmap = page.get_pixmap(matrix=pymupdf.Matrix(2.2, 2.2), alpha=False)
            return Image.open(io.BytesIO(pixmap.tobytes("png")))
    return Image.open(io.BytesIO(data))


def _preprocess(image: Image.Image) -> Image.Image:
    image = image.convert("L")
    if image.width < 1100:
        scale = 1100 / max(1, image.width)
        image = image.resize((int(image.width * scale), int(image.height * scale)))
    image = ImageOps.autocontrast(image)
    return image


def _ocr_lines(image: Image.Image) -> tuple[str, list[dict], float]:
    data = pytesseract.image_to_data(image, output_type=Output.DICT, config="--psm 6")
    grouped: dict[tuple, list] = {}
    confidences = []
    for index, text in enumerate(data.get("text", [])):
        text = (text or "").strip()
        if not text:
            continue
        try:
            confidence = float(data["conf"][index])
        except (TypeError, ValueError):
            confidence = -1
        if confidence < 0:
            continue
        key = (data["block_num"][index], data["par_num"][index], data["line_num"][index])
        grouped.setdefault(key, []).append(
            {
                "text": text,
                "conf": confidence,
                "top": data["top"][index],
                "height": data["height"][index],
            }
        )
        confidences.append(confidence)
    lines = []
    for values in grouped.values():
        text = " ".join(item["text"] for item in values).strip()
        if not text:
            continue
        lines.append(
            {
                "text": text,
                "conf": sum(item["conf"] for item in values) / len(values),
                "top": min(item["top"] for item in values),
                "height": max(item["height"] for item in values),
            }
        )
    lines.sort(key=lambda item: item["top"])
    raw_text = "\n".join(item["text"] for item in lines)
    average = sum(confidences) / len(confidences) if confidences else 0.0
    return raw_text, lines, average


def _pick_title(lines: list[dict]) -> tuple[str, float, set[str]]:
    label_re = re.compile(
        r"^\s*(date|time|location|category|about|where|when|join|register|rsvp|free|food)\b[:\-.]?",
        re.IGNORECASE,
    )
    candidates = [
        line for line in lines
        if 3 <= len(line["text"]) <= 100
        and not LOCATION_HINTS.search(line["text"])
        and not label_re.search(line["text"])
        and not re.search(r"\b(join|free|food|rsvp)\b", line["text"], re.IGNORECASE)
    ]
    if not candidates:
        return ("Untitled Event", 0.1, set())
    best = max(candidates, key=lambda line: (line["height"], -line["top"], len(line["text"])))
    heading = [best]
    best_index = lines.index(best)
    for step in (-1, 1):
        index = best_index + step
        while (
            0 <= index < len(lines)
            and lines[index] in candidates
            and lines[index]["height"] >= best["height"] * 0.7
        ):
            if step < 0:
                heading.insert(0, lines[index])
            else:
                heading.append(lines[index])
            index += step
    title = " ".join(line["text"].strip(" .:-") for line in heading)[:160]
    confidence = min(0.98, 0.45 + min(line["conf"] for line in heading) / 250)
    return title, confidence, {line["text"] for line in heading}


def _parse_date(raw_text: str) -> tuple[str, float]:
    for pattern in DATE_PATTERNS:
        match = re.search(pattern, raw_text, re.IGNORECASE)
        if not match:
            continue
        try:
            value = date_parser.parse(match.group(0), fuzzy=True, default=datetime.now())
            return value.date().isoformat(), 0.92
        except (ValueError, OverflowError):
            continue
    return "", 0.0


def _parse_clock(value: str, default: datetime) -> Optional[datetime]:
    cleaned = value.lower().replace(".", "").strip()
    try:
        return date_parser.parse(cleaned, default=default)
    except (ValueError, OverflowError):
        return None


def _parse_times(raw_text: str) -> tuple[str, str, float]:
    match = TIME_RANGE_RE.search(raw_text)
    now = datetime.now().replace(minute=0, second=0, microsecond=0)
    if match:
        start = _parse_clock(match.group(1), now)
        end = _parse_clock(match.group(2), now)
        if start and not end:
            end = start + timedelta(hours=2)
        if start and end:
            if end <= start:
                end += timedelta(hours=12)
            return start.strftime("%H:%M"), end.strftime("%H:%M"), 0.9
    single = SINGLE_TIME_RE.search(raw_text)
    if single:
        start = _parse_clock(single.group(0), now)
        if start:
            return start.strftime("%H:%M"), (start + timedelta(hours=2)).strftime("%H:%M"), 0.6
    return "18:00", "20:00", 0.0


def _parse_location(lines: list[dict]) -> tuple[str, float]:
    for index, line in enumerate(lines):
        if LOCATION_LABEL_RE.search(line["text"]):
            candidate = LOCATION_LABEL_RE.split(line["text"], maxsplit=1)[-1].strip()
            if candidate:
                return candidate, min(0.95, 0.45 + line["conf"] / 220)
            if index + 1 < len(lines):
                return lines[index + 1]["text"], 0.7
    for line in lines:
        if LOCATION_HINTS.search(line["text"]) and len(line["text"]) < 120:
            return line["text"], min(0.9, 0.35 + line["conf"] / 240)
    return "", 0.0


def _parse_category(raw_text: str) -> tuple[str, float]:
    lowered = f" {raw_text.lower()} "
    scores = {
        category: sum(1 for keyword in keywords if keyword in lowered)
        for category, keywords in CATEGORY_KEYWORDS.items()
    }
    category, score = max(scores.items(), key=lambda item: item[1])
    if score <= 0:
        return "Other", 0.0
    return category, min(0.9, 0.35 + score * 0.15)


def _parse_campus(raw_text: str) -> tuple[str, float]:
    for campus in ("BMCC", "Baruch", "Hunter", "City Tech", "Queens College", "Queens"):
        if re.search(rf"\b{re.escape(campus)}\b", raw_text, re.IGNORECASE):
            return ("Queens" if campus == "Queens College" else campus), 0.9
    return "", 0.0


def extract_flyer(
    data: bytes,
    filename: str,
    tesseract_cmd: Optional[str] = None,
) -> dict:
    kind = validate_upload(filename, data)
    _configure_tesseract(tesseract_cmd)
    try:
        image = _load_image(data, kind)
        image = _preprocess(image)
        raw_text, lines, ocr_confidence = _ocr_lines(image)
    except pytesseract.TesseractNotFoundError as exc:
        raise ExtractionError(
            "OCR is not available. Install Tesseract or set TESSERACT_CMD, then try again."
        ) from exc
    except Exception as exc:
        raise ExtractionError("We could not read that flyer. Try a clearer image or enter details manually.") from exc

    if not raw_text.strip():
        raise ExtractionError("No readable text was found. Try a higher-resolution image or enter details manually.")

    result = parse_flyer_text(lines)
    result["confidence"]["ocr"] = round(ocr_confidence / 100, 2)
    return result


def parse_flyer_text(lines: list[dict]) -> dict:
    raw_text = "\n".join(line["text"] for line in lines)
    title, title_confidence, used_lines = _pick_title(lines)
    event_date, date_confidence = _parse_date(raw_text)
    start_time, end_time, time_confidence = _parse_times(raw_text)
    location, location_confidence = _parse_location(lines)
    category, category_confidence = _parse_category(raw_text)
    campus, campus_confidence = _parse_campus(raw_text)

    description_lines = [
        line["text"] for line in lines
        if line["text"] not in used_lines and len(line["text"]) > 12
    ]
    description = " ".join(description_lines[:8])[:1000]
    description_confidence = 0.55 if description else 0.0

    confidence = {
        "title": round(title_confidence, 2),
        "date": round(date_confidence, 2),
        "start_time": round(time_confidence, 2),
        "end_time": round(time_confidence, 2),
        "location": round(location_confidence, 2),
        "category": round(category_confidence, 2),
        "description": round(description_confidence, 2),
        "campus": campus_confidence,
    }
    warnings = [key for key, value in confidence.items() if key != "ocr" and value < 0.5]
    return {
        "fields": {
            "title": title,
            "event_date": event_date or datetime.now().date().isoformat(),
            "start_time": start_time,
            "end_time": end_time,
            "location": location,
            "category": category,
            "campus": campus,
            "description": description,
        },
        "confidence": confidence,
        "warnings": warnings,
        "raw_text": raw_text,
    }
