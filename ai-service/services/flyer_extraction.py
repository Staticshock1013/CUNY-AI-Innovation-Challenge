"""
Flyer extraction service — uses OCR and NLP to pull event details from images.
"""


def extract_flyer(image_bytes: bytes) -> dict:
    """
    Extracts event metadata from a flyer image.
    Returns title, date, location, and description.
    TODO: Integrate pytesseract + NLP extraction pipeline.
    """
    return {
        "title": "",
        "date": "",
        "location": "",
        "description": "",
    }
