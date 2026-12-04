# Implementation Plan

**Project**: CUNY AI Innovation Challenge  
**Timeline**: 4-week sprint (hackathon scope)

---

## Phase Overview

| Phase | Focus | Duration |
|-------|-------|----------|
| 1 — Foundation | Project scaffold, CI, DB schema, auth | Week 1 |
| 2 — Core Features | Club directory, recommendations, flyer extraction | Week 2 |
| 3 — AI Polish | Scheduling, analytics, UI with Carbon DS | Week 3 |
| 4 — Demo Prep | Testing, documentation, demo script, cleanup | Week 4 |

---

## Phase 1 — Foundation (Week 1)

### Backend
- [x] Spring Boot project scaffold (`pom.xml`, application structure)
- [x] PostgreSQL schema: `students`, `clubs`, `events`, `memberships`, `rsvps`
- [ ] Spring Security: registration, login, session management
- [ ] Flyway migrations for DB schema
- [ ] Basic `ClubController` and `EventController` with stub responses

### AI Service
- [x] FastAPI app scaffold (`app.py`, `requirements.txt`)
- [x] Service stubs: `recommendations.py`, `flyer_extraction.py`, `scheduling.py`, `analytics.py`
- [ ] `/health` endpoint + Docker-ready setup

### Infrastructure
- [x] GitHub repo + `.gitignore` + `.env.example`
- [x] GitHub Actions CI workflow (Java + Python)
- [x] `run.sh` / `run.ps1` launchers

---

## Phase 2 — Core Features (Week 2)

### Backend
- [ ] `GET /api/v1/clubs` — club listing with search + category filter
- [ ] `POST /api/v1/clubs/{id}/join` — club membership
- [ ] `GET /api/v1/events` — event listing
- [ ] `POST /api/v1/events/rsvp` — RSVP to event
- [ ] `POST /api/v1/events/flyer` — delegate to AI service, save result

### AI Service
- [ ] `POST /api/v1/ai/flyer` — pytesseract OCR + spaCy NLP extraction
- [ ] `POST /api/v1/ai/recommendations` — scikit-learn collaborative filtering stub with seed data
- [ ] Unit tests for both services

### Frontend
- [ ] Carbon DS layout: header, 16-column grid, footer
- [ ] Club directory page (search + filter + Club Tiles)
- [ ] Event flyer upload page (drop zone + extraction result panel)

---

## Phase 3 — AI Polish (Week 3)

### AI Service
- [ ] Improve recommendation model with interest-based content filtering
- [ ] `POST /api/v1/ai/schedule` — conflict detection logic
- [ ] `GET /api/v1/ai/analytics/{clubId}` — engagement metrics

### Backend
- [ ] `GET /api/v1/clubs/{id}/analytics` — organizer analytics endpoint
- [ ] `GET /api/v1/students/me/schedule` — student calendar view

### Frontend
- [ ] Student dashboard: "Recommended for You" strip
- [ ] Scheduling conflict modal (Carbon Modal)
- [ ] Organizer analytics dashboard (Carbon DataTable + BarChart)
- [ ] WCAG 2.1 AA audit and fixes

---

## Phase 4 — Demo Prep (Week 4)

- [ ] End-to-end integration testing (happy path)
- [ ] Seed database with realistic CUNY club and event data
- [ ] Load sample flyer (`data/sample_flyer.png`) for demo
- [ ] Final DEMO_SCRIPT.md walkthrough rehearsal
- [ ] Update all documentation
- [ ] Tag release `v1.0.0` on GitHub
- [ ] Record 2-minute demo video (optional)

---

## Risks & Mitigations

| Risk | Likelihood | Mitigation |
|------|-----------|------------|
| OCR accuracy low on stylized flyers | Medium | Add pre-processing (contrast, resize) + fallback to manual entry |
| Recommendation cold-start (no interaction data) | High | Use interest-based content filtering as fallback |
| Spring Boot + Python service latency | Low | Use async calls; show Carbon `InlineLoading` spinner |
| CUNY email verification not available | Medium | Accept any valid email format for hackathon scope |

---

## Team Roles (Suggested)

| Role | Responsibilities |
|------|-----------------|
| Backend Lead | Spring Boot, DB schema, auth, REST controllers |
| AI/ML Lead | Python service, OCR pipeline, recommendation model |
| Frontend Lead | Thymeleaf templates, Carbon DS integration |
| DevOps / Docs | CI pipeline, seed data, documentation, demo |
