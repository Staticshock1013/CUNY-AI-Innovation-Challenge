# Rubric Mapping

| Criterion | How CUNY ClubHub addresses it | Where |
|---|---|---|
| Working web application | One integrated Flask app with server-rendered UI and SQLite persistence | `app/`, `wsgi.py` |
| Required technologies | Python backend/AI, HTML/Jinja templates, custom CSS, HTMX | `app/`, `app/templates`, `app/static` |
| CUNY campus selection | Carbon-aligned searchable picker, profile persistence, global campus filtering | `app/cuny.py`, `app/templates/components/_campus_picker.html` |
| Interactive UI | HTMX search, join/leave, RSVP, notification settings, modals, toasts, dialogs, responsive nav | `app/templates`, `app/static/js/app.js` |
| Two roles | Per-club `MEMBER`/`OFFICER` memberships | `app/models.py`, `app/auth/decorators.py` |
| Form handling + validation | WTForms for registration, clubs, events, settings, flyer review | `app/forms.py` |
| Login | Username/password session auth; no email required | `app/auth/routes.py` |
| Officer-only event creation | Server-side `require_officer` checks | `app/clubs/routes.py` |
| Officer-only announcements | Server-side `require_officer` checks | `app/clubs/routes.py` |
| Notification opt-in | SMS phone + optional calendar email + alert toggles | `app/notifications/` |
| AI flyer extraction | Tesseract OCR, field parsing, confidence, review/publish | `app/ai/ocr.py`, `app/officer_routes.py` |
| Personalized recommendations | Synonym-expanded TF-IDF + factors + explanations | `app/ai/recommend.py` |
| Schedule compatibility | Actual time-range fit/partial/conflict | `app/ai/schedule.py` |
| Calendar integration | Google Calendar URL + ICS download | `app/events/calendar.py` |
| Notification extensibility | Sender protocol + simulated/Twilio adapters | `app/notifications/senders.py` |
| Analytics | Club health + category coverage | `app/ai/analytics.py`, `app/templates/analytics.html` |
| Responsive design | Desktop sidebar + mobile bottom nav, CSS breakpoints | `app/static/css/styles.css` |
| Accessibility | Labels, focus states, ARIA errors, reduced motion | Templates + CSS |
| Testing | 42 pytest tests, including copy and UTF-8 checks | `tests/` |
| Documentation | Architecture, API, design, security, demo, test report | `docs/` |
