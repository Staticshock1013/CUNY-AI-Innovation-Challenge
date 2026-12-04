# AGENTS.md — AI Agent Guidelines

This file gives AI coding agents context for working in this repository.

## Project Purpose

CUNY ClubHub is an AI-powered college club management and event discovery platform. Students discover clubs and events, get semantic recommendations, check schedule fit, join clubs, RSVP, and manage SMS-first notifications. Club officers manage clubs, publish events and announcements, extract event details from flyers with local OCR, and review analytics.

## Repository Layout

| Path | Description |
|------|-------------|
| `app/` | Flask application factory, models, forms, routes, templates, static assets |
| `app/ai/` | Local OCR, semantic recommendations, schedule compatibility, analytics |
| `app/templates/` | Jinja2 templates and HTMX fragments |
| `app/static/` | Custom CSS, JS, local SVG artwork, vendored HTMX |
| `tests/` | pytest suite and sample flyer fixture |
| `docs/` | Architecture, API contracts, design system, PRD, security, demo |
| `data/` | Small seed/research data only |
| `instance/` | Generated SQLite database and uploads — never commit |

## Key Conventions

- Python package root: `app`
- App factory: `create_app()` in `app/__init__.py`
- Flask runs locally on `http://localhost:5000` through Waitress
- Database: SQLite at `instance/clubhub.sqlite3`
- AI modules are inside the web app; there is **no separate AI microservice**
- Templates use Jinja2 + HTMX; no JavaScript framework
- Authentication: username/password only; email is never required for login
- Roles are **per club**: `MEMBER` and `OFFICER`
- Campus codes live in `app/cuny.py`; the selected campus is stored on `UserPreference.campus`
- Campus picker selection filters dashboard, Discover, recommendations, and events
- Demo club names come from `app/seed_data/cuny_clubs.py` and CUNY directory data

## Architecture Rules

- Do not add Java, Spring, Maven, PostgreSQL, Thymeleaf, Carbon, or a separate FastAPI service.
- Keep AI logic testable as pure Python functions in `app/ai/`.
- Officer authorization must be enforced server-side, not only hidden in templates.
- Use `officer_required` / `require_officer()` for officer routes.
- Preserve CSRF protection on all state-changing requests.
- Keep notification delivery behind the `SmsSender` interface; simulated delivery is the default.
- Google Calendar links and `.ics` downloads must remain functional without external credentials.
- Keep the UI responsive and accessible.
- For Carbon component, usage, or accessibility work, use the vendored Carbon Web Components and consult `docs/CARBON_MCP.md`.
- Carbon MCP is configured in `opencode.json` (`https://mcp.carbondesignsystem.com/mcp`); sign in via `/mcps` with an IBMid. Do not make builds or tests depend on the hosted MCP server.
- Do not add a Carbon runtime dependency or convert the Flask/Jinja frontend to React unless explicitly requested.

## Do Not

- Commit `.env`, secrets, `instance/`, uploaded flyers, SQLite files, or virtualenvs.
- Hardcode credentials.
- Break documented routes/contracts without updating `docs/API_CONTRACTS.md`.
- Remove the simulated notification fallback.
- Introduce a real external AI/notification provider as a hard dependency.

## Commands

```powershell
# install
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# run
.\run.ps1

# test
.\.venv\Scripts\python.exe -m pytest -q

# reset demo database
.\.venv\Scripts\python.exe -m flask --app wsgi reset-db
```
