# Contributing

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Tesseract OCR is required for live flyer extraction:

```powershell
winget install --id UB-Mannheim.TesseractOCR --exact --accept-package-agreements --accept-source-agreements
```

## Development workflow

- Use feature branches and open a pull request before merging.
- Keep API/HTMX contracts updated in `docs/API_CONTRACTS.md`.
- Add or update tests for every behavior change.
- Do not commit secrets, `instance/`, uploads, or generated databases.

## Style

- Python: PEP 8, descriptive names, type hints where useful.
- Templates: reusable Jinja partials, semantic HTML, accessible labels.
- CSS: use design tokens in `app/static/css/styles.css`; keep responsive breakpoints.
- JavaScript: minimal vanilla JS for UI behavior and HTMX integration.

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## Pull request checklist

- [ ] Tests pass
- [ ] Officer-only actions enforced server-side
- [ ] Notifications and calendar behavior verified
- [ ] Responsive layout checked
- [ ] Documentation updated
- [ ] No secrets or generated files staged
