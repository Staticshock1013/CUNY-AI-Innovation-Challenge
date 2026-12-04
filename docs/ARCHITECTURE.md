# Architecture

## System Overview

```
┌─────────────────────────────────────┐
│          Browser / Client           │
└──────────────┬──────────────────────┘
               │ HTTP
┌──────────────▼──────────────────────┐
│     Spring Boot Backend (8080)      │
│  - REST API                         │
│  - Thymeleaf rendering              │
│  - Business logic                   │
└──────────────┬──────────────────────┘
               │ HTTP (internal)
┌──────────────▼──────────────────────┐
│     Python AI Service (8000)        │
│  - Recommendations                  │
│  - Flyer extraction (OCR/NLP)       │
│  - Scheduling assistant             │
│  - Analytics                        │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│          PostgreSQL DB              │
└─────────────────────────────────────┘
```

## Component Responsibilities

### Spring Boot Backend
- Handles all user-facing HTTP requests
- Manages authentication and session
- Delegates AI tasks to the Python service via REST
- Owns the primary database schema

### Python AI Service
- Stateless microservice called by the backend
- Runs ML models and NLP pipelines
- Returns structured JSON responses

## Data Flow: Club Recommendation

1. Student logs in → Spring Boot loads profile
2. Backend calls `POST /api/ai/recommendations` with student interests
3. Python service runs collaborative filtering model
4. Results returned to backend → rendered in Thymeleaf template

## Data Flow: Flyer Extraction

1. Club organizer uploads flyer image
2. Backend stores file, calls `POST /api/ai/flyer`
3. Python service runs OCR + NLP extraction
4. Extracted event fields (title, date, location) returned and saved to DB

## Technology Choices

| Layer | Technology | Reason |
|-------|-----------|--------|
| Backend | Spring Boot (Java 17) | Strong typing, enterprise ecosystem |
| AI Service | FastAPI (Python) | Fast async, ML library ecosystem |
| Frontend | Thymeleaf | Server-side rendering, simple deployment |
| Database | PostgreSQL | Reliable relational store |
| CI | GitHub Actions | Native GitHub integration |
