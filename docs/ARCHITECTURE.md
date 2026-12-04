# Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────┐
│                   Browser / Client                       │
│            (Carbon Design System UI)                     │
└─────────────────────┬───────────────────────────────────┘
                      │ HTTPS
┌─────────────────────▼───────────────────────────────────┐
│          Spring Boot Backend  :8080                      │
│  ┌────────────────┐  ┌────────────────┐                 │
│  │  REST API      │  │  Thymeleaf     │                 │
│  │  Controllers   │  │  Templates     │                 │
│  └────────┬───────┘  └───────-────────┘                 │
│           │ Service Layer                                │
│  ┌────────▼───────────────────────────┐                 │
│  │  Business Logic / JPA Repositories │                 │
│  └────────┬───────────────────────────┘                 │
└───────────┼─────────────────────────────────────────────┘
            │ Internal HTTP
┌───────────▼─────────────────────────────────────────────┐
│          Python AI Service  :8000  (FastAPI)             │
│  ┌────────────────┐  ┌───────────────────────┐          │
│  │ Recommendations│  │  Flyer Extraction     │          │
│  │ (collab filter)│  │  (OCR + NLP)          │          │
│  └────────────────┘  └───────────────────────┘          │
│  ┌────────────────┐  ┌───────────────────────┐          │
│  │  Scheduling    │  │  Analytics            │          │
│  │  Assistant     │  │  Engine               │          │
│  └────────────────┘  └───────────────────────┘          │
└───────────┬─────────────────────────────────────────────┘
            │ JDBC / JPA
┌───────────▼─────────────────────────────────────────────┐
│                    PostgreSQL  :5432                      │
└─────────────────────────────────────────────────────────┘
```

## Component Responsibilities

### Spring Boot Backend (Java 17)
- Handles all user-facing HTTP requests and session management
- Manages authentication (Spring Security)
- Delegates AI tasks to the Python service via synchronous REST calls
- Owns all database schema and migrations (Flyway)
- Renders Thymeleaf templates with Carbon component markup

### Python AI Service (FastAPI)
- Stateless microservice — no DB ownership
- Runs ML models and NLP pipelines
- Exposes a versioned REST API (`/api/v1/ai/`)
- Returns structured JSON responses to the backend

### Database (PostgreSQL)
- Single source of truth for all application data
- Tables: `students`, `clubs`, `events`, `memberships`, `rsvps`, `flyer_extractions`

## Data Flows

### Club Recommendation Flow
```
Student login
  → Backend loads student profile + interests
  → POST /api/v1/ai/recommendations {studentId, interests}
  → Python collab-filter model scores clubs
  → Ranked club list returned to backend
  → Rendered on Dashboard via Thymeleaf
```

### Flyer Extraction Flow
```
Organizer uploads image
  → Backend saves file to /tmp, calls POST /api/v1/ai/flyer
  → Python: pytesseract OCR → raw text
  → NLP pipeline extracts title, date, location, description
  → Structured JSON returned
  → Backend saves event record to DB
  → Organizer sees pre-filled event form
```

### Scheduling Flow
```
Student clicks "Add to Calendar"
  → Backend fetches student's existing events from DB
  → POST /api/v1/ai/schedule {existingEvents}
  → Python detects conflicts, suggests alternatives
  → Response rendered as calendar suggestion UI
```

## Technology Choices

| Layer | Technology | Reason |
|-------|-----------|--------|
| Backend | Spring Boot 3 (Java 17) | Strong typing, enterprise ecosystem, CUNY familiarity |
| AI Service | FastAPI (Python 3.10) | Fast async, rich ML/NLP library ecosystem |
| Frontend | Thymeleaf + Carbon DS | Server-side rendering, IBM Carbon accessibility compliance |
| Database | PostgreSQL 15 | Reliable, open-source relational store |
| ORM | Spring Data JPA / Hibernate | Standard Java persistence |
| CI/CD | GitHub Actions | Native GitHub integration |
| Containerization | Docker Compose (local dev) | Reproducible local environment |

## Deployment (Local Development)

```
docker-compose up      # starts Postgres
./run.sh               # starts AI service (port 8000) + Spring Boot (port 8080)
```

## Security Boundaries

- The Python AI service is **not** exposed to the public internet — only the Spring Boot backend calls it
- All student data access requires an authenticated session
- Secrets are injected via environment variables (see `.env.example`)
- See [SECURITY.md](SECURITY.md) for full threat model
