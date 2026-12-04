# AGENTS.md — Permanent Project Instructions

> **This file is the authoritative source of truth for all AI agents (Bob, Copilot, Cursor, etc.)
> working in this repository. Read it before making any changes.**

---

## Project Identity

| Field | Value |
|-------|-------|
| **Product name** | CUNY ClubHub |
| **Tagline** | Your Campus, Connected. |
| **Competition** | CUNY AI Innovation Challenge (AI Tech Track) + IBM Best of Bob |
| **Repository** | https://github.com/jamar712/CUNY-AI-Innovation-Challenge |
| **Primary language** | Python 3.9+ |
| **Framework** | Flask 3.x (Blueprints pattern) |
| **UI** | IBM Carbon Design System v11 (CDN, g100 dark theme) |
| **Status** | Active development |

---

## Approved Technology Stack

| Layer | Technology | Notes |
|-------|-----------|-------|
| Web framework | Flask 3.x | Python — **not Java** |
| AI microservice | FastAPI (Python) | `ai-service/` directory |
| UI design system | IBM Carbon Design System v11 | CDN via unpkg; CUNY navy override |
| Font | IBM Plex Sans | Google Fonts CDN |
| Templating | Jinja2 (Flask default) | `app/templates/` |
| Static assets | Custom CSS + JS | `app/static/` |
| Data (dev) | In-memory Python dicts | `app/data.py` — replace with DB in prod |
| CI | GitHub Actions | `.github/workflows/ci.yml` |
| MCP | Carbon MCP (pending Node.js install) | Config in `.bob/mcp.json` when ready |

**Do NOT introduce Java, Spring Boot, or Thymeleaf.** The team has explicitly chosen Python/Flask.

---

## Repository Layout

```
cuny-ai-innovation-challenge/
├── app/                        ← Flask web application (PRIMARY)
│   ├── __init__.py             ← App factory (create_app)
│   ├── data.py                 ← In-memory seed data
│   ├── routes/
│   │   ├── auth.py             ← /auth/login, /auth/register, /auth/logout
│   │   ├── clubs.py            ← /clubs/, /clubs/<id>, /clubs/<id>/join
│   │   ├── events.py           ← /events/, /events/<id>, /events/flyer
│   │   └── main.py             ← /, /discover, /notifications, /involvement, /officer-tools, /settings
│   ├── templates/              ← Jinja2 templates
│   │   ├── base.html           ← Carbon header + side nav layout
│   │   ├── index.html          ← Dashboard (hero, recommendations, events, quick actions)
│   │   ├── discover.html       ← Discover page
│   │   ├── clubs.html          ← Club directory
│   │   ├── club_detail.html    ← Club detail
│   │   ├── events.html         ← Events list
│   │   ├── event_detail.html   ← Event detail
│   │   ├── flyer.html          ← Flyer upload + extraction result
│   │   ├── notifications.html  ← Notification feed
│   │   ├── involvement.html    ← My clubs
│   │   ├── officer_tools.html  ← Officer dashboard
│   │   ├── settings.html       ← User settings + notification toggles
│   │   ├── login.html          ← Login (standalone, no base layout)
│   │   └── register.html       ← Register (standalone)
│   └── static/
│       ├── css/app.css         ← Carbon token overrides + custom components
│       └── js/app.js           ← Drop zone, global search
├── ai-service/                 ← Python FastAPI AI microservice
│   ├── app.py
│   ├── requirements.txt
│   └── services/
│       ├── recommendations.py  ← Collaborative filtering (stub → implement)
│       ├── flyer_extraction.py ← OCR + NLP (stub → implement)
│       ├── scheduling.py       ← Conflict detection (stub → implement)
│       └── analytics.py        ← Engagement metrics (stub → implement)
├── docs/                       ← 14 documentation files (do not delete)
├── run_app.py                  ← Flask entry point (port 8080)
├── requirements.txt            ← Flask dependency
└── AGENTS.md                   ← This file
```

---

## Carbon Design System Usage

- **Theme**: g100 (dark) applied via `<body class="cds--g100">`
- **CDN**: `https://unpkg.com/@carbon/styles@1/css/styles.css`
- **Custom tokens** (CUNY brand) set in `app/static/css/app.css` `:root` block
- **CSS class prefix convention**:
  - Carbon classes: `cds--*` (from CDN)
  - Project custom classes: `ch-*` (ClubHub custom)
  - Layout/utility: plain semantic names (`hero`, `widget`, `page-header`, etc.)
- **Do NOT** use Bootstrap, Tailwind, or any other CSS framework

### Key CSS tokens (CUNY overrides)
```css
--cds-background:    #0d1b35   /* CUNY navy */
--cds-layer:         #132040
--cds-interactive:   #0f62fe   /* Carbon blue */
--cds-brand-01:      #003399   /* CUNY official blue */
--cds-brand-02:      #ffcc00   /* CUNY gold */
```

---

## Coding Conventions

### Python / Flask
- Blueprints: one file per domain (`main`, `clubs`, `events`, `auth`)
- All view functions must pass `user` and `unread_count` to templates
- In-memory data lives in `app/data.py` — single source for dev; never import DB libs in routes
- Use `session` for user state mutations (join, RSVP)
- Flash messages use categories `success` or `error` only

### Jinja2 Templates
- All page templates `{% extends "base.html" %}`
- Auth pages (`login.html`, `register.html`) are standalone (no base)
- Use `ch-tag ch-tag--blue/green/yellow/dark` for all badge/tag elements
- Use `btn-primary`, `btn-outline`, `btn-ghost`, `btn-success` for all buttons
- Use `ch-card` for all club/event row cards

### Do NOT
- Do not add `@import` or external CSS beyond the two CDN links in `base.html`
- Do not add jQuery or any JS framework — vanilla JS only in `app.js`
- Do not commit `.env` or any file with real credentials
- Do not regenerate or overwrite templates without reading them first
- Do not introduce Java, Spring Boot, or Thymeleaf

---

## Running the App

```bash
cd ~/Projects/cuny-ai-innovation-challenge
pip3 install flask
python3 run_app.py
# → http://localhost:8080
```

---

## Implementation Checklist

### ✅ Done
- [x] Project scaffold (all directories, CI, docs)
- [x] 14 documentation files (PRD, Architecture, API Contracts, Responsible AI, Security, etc.)
- [x] Flask app with 8 pages + auth
- [x] Carbon Design System v11 CDN integration (g100 theme)
- [x] CUNY brand token overrides
- [x] In-memory seed data (6 clubs, 4 events, 4 notifications)
- [x] RSVP and Join functionality (session-based)
- [x] Officer Tools flyer upload page
- [x] Notification settings toggles
- [x] Responsive layout (768px breakpoint)

### 🔄 In Progress
- [ ] Wire up Python AI service stubs with real logic
- [ ] Carbon MCP server (requires Node.js — user installing)

### 📋 Pending
- [ ] Implement `recommendations.py` — content-based filtering on interests
- [ ] Implement `flyer_extraction.py` — pytesseract OCR + spaCy NER
- [ ] Implement `scheduling.py` — conflict detection
- [ ] Implement `analytics.py` — engagement rate computation
- [ ] Connect Flask routes to AI service via `requests` calls
- [ ] Add seed data files (`data/clubs.json`, `data/events.json`)
- [ ] Add `pytest` test suite for all 4 AI services
- [ ] Configure Carbon MCP in `.bob/mcp.json`
- [ ] Push latest changes to GitHub (new token required)

---

## Bob Prompt Log

See `docs/BOB_PROMPT_LOG.md` for a full record of AI-assisted development sessions.

---

## Competition Rubric Quick Reference

| Criterion | Points | Evidence |
|-----------|--------|---------|
| Problem Identification | 20 | docs/PRD.md, docs/USER_RESEARCH.md |
| AI Innovation | 25 | ai-service/services/, app/routes/events.py (flyer) |
| UX & Design | 20 | Carbon DS, WCAG 2.1 AA, docs/DESIGN_SYSTEM.md |
| Responsible AI | 15 | docs/RESPONSIBLE_AI.md |
| Code Quality | 10 | CI, tests, docs, structure |
| Demo | 10 | docs/DEMO_SCRIPT.md |
