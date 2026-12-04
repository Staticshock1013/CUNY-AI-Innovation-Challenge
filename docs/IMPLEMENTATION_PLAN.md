# Implementation Plan

## Delivered

### Foundation
- [x] Flask application factory, blueprints, configuration
- [x] SQLite + SQLAlchemy models and migration tooling
- [x] Demo seed command with clubs, users, memberships, events, announcements, notifications
- [x] Flask-Login, Flask-WTF CSRF, password hashing
- [x] GitHub Actions CI switched to Python/pytest
- [x] Replace Java/FastAPI scaffold with the integrated Flask app
- [x] Responsive CUNY ClubHub shell and design system

### Authentication & roles
- [x] Username/password registration and login
- [x] Unique case-insensitive usernames, no required email
- [x] Per-club Member/Officer memberships
- [x] Server-side officer authorization
- [x] Profile and availability preferences

### Clubs & events
- [x] Discover/search/filter/sort
- [x] Club create/edit/delete and first-officer assignment
- [x] Instant join/leave
- [x] Member roster add/remove/role toggle
- [x] Event creation and RSVP
- [x] Announcements
- [x] Dashboard and recommendation surface

### Notifications & calendar
- [x] SMS-primary preferences with phone validation
- [x] Optional event-only calendar email
- [x] In-app notification center and officer outbox
- [x] Simulated SMS sender
- [x] Twilio-ready sender adapter
- [x] Google Calendar links and ICS downloads

### AI
- [x] Local Tesseract OCR flyer extraction
- [x] Layout-aware title/date/time/location/category parsing
- [x] Confidence scores and review form
- [x] Flyer upload → review → publish flow
- [x] Synonym-expanded TF-IDF semantic recommendations
- [x] Structured explanations and score factors
- [x] Time-range schedule compatibility (`FIT`/`PARTIAL`/`CONFLICT`)
- [x] Club health analytics

### Quality
- [x] 42 pytest tests covering auth, roles, clubs, events, RSVP, notifications, calendar, OCR, recommendations, schedule, analytics, and flyer review
- [x] Sample flyer fixture
- [x] Documentation refreshed for Flask/SQLite/custom design

## Next steps

- [ ] Optional Google Calendar OAuth insertion (links/ICS already work)
- [ ] Optional SMTP calendar email delivery
- [ ] Twilio production verification and delivery callbacks
- [ ] Expand OCR test coverage with stylized real-world flyers
- [ ] Add Playwright browser E2E tests
- [ ] Add deployment configuration for a hosted environment

## Risks

| Risk | Mitigation |
|---|---|
| Stylized flyers reduce OCR accuracy | Preprocessing, confidence display, manual review/fallback |
| No interaction history for recommendations | Interest/semantic content filtering + availability |
| Simulated notifications could be mistaken for real | UI labels and README state clearly |
| SQLite concurrency | Suitable for demo; switch database URL for production |
| Python package compatibility | Pinned requirements and tests |

### Campus selection (2026-12-04)
- [x] Added 19 undergraduate CUNY colleges plus All CUNY.
- [x] Added Carbon-aligned searchable campus dropdown with keyboard and mobile support.
- [x] Persisted campus selection to user preferences with safe SQLite schema upgrade.
- [x] Filtered the dashboard, Discover, recommendations, and events by selected campus.
- [x] Seeded six curated clubs for every undergraduate college (114 total).
- [x] Added campus officer/member demo accounts, campus events, and announcements.
- [x] Added campus selection and seed-data tests.

### Copy and grammar pass (2026-12-04)
- [x] Corrected in-app labels, flash messages, and empty states.
- [x] Added pluralization for dynamic counts.
- [x] Rewrote AI recommendation explanations for natural language.
- [x] Normalized display names for directory-sourced clubs while preserving source notes.
- [x] Repaired documentation encoding and grammar issues.
- [x] Added copy/pluralization/UTF-8 tests.

### Carbon Builder installation (2026-12-04)
- [x] Installed project-scoped Carbon Builder skill in `.opencode/skills/carbon-builder/`.
- [x] Added project `opencode.json` for the hosted Carbon MCP server.
- [x] Documented IBMid authentication and verification in `docs/CARBON_MCP.md`.
- [x] Added an AGENTS.md rule requiring Carbon MCP verification for Carbon design/accessibility work.
- [ ] Complete IBMid OAuth sign-in.

### Carbon Web Components (2026-12-04)
- [x] Replaced Carbon MCP dependency with official public Carbon assets.
- [x] Vendored Carbon Web Components 2.69.0, Carbon styles 1.121.0, and IBM Plex Sans locally.
- [x] Added Carbon theme tokens, IBM Plex typography, and skip-to-content.
- [x] Adopted Carbon buttons on authentication, preferences, notification settings, club forms, and event/announcement publishing.
- [x] Verified Carbon form submission, modal actions, and offline asset loading with Playwright.
- [ ] Continue selective migration for search, toggles, tags, notifications, and data tables.
