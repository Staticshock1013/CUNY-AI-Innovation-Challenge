# AGENTS.md — AI Agent Guidelines

This file provides context and instructions for AI coding agents (e.g. GitHub Copilot, Bob, Cursor) working in this repository.

## Project Purpose

An AI-powered CUNY club and event discovery platform. The system recommends clubs, extracts event details from flyers, assists with scheduling, and surfaces analytics for student organizations.

## Repository Layout

| Path | Description |
|------|-------------|
| `src/` | Java Spring Boot backend |
| `ai-service/` | Python FastAPI AI microservice |
| `docs/` | Architecture, API, and design docs |
| `data/` | Seed data and datasets |
| `.github/workflows/` | CI pipeline definitions |

## Key Conventions

- Java package root: `edu.cuny.aichallenge`
- Python service base URL: `http://localhost:8000`
- Spring Boot runs on port `8080`
- All AI endpoints live under `/api/ai/`

## AI Service Modules

| Module | File | Responsibility |
|--------|------|----------------|
| Recommendations | `ai-service/services/recommendations.py` | Personalized club/event suggestions |
| Flyer Extraction | `ai-service/services/flyer_extraction.py` | OCR + NLP on event flyers |
| Scheduling | `ai-service/services/scheduling.py` | Conflict detection and calendar suggestions |
| Analytics | `ai-service/services/analytics.py` | Engagement metrics and trend analysis |

## Do Not

- Hardcode credentials — use `.env` / environment variables
- Commit large binary files or datasets to the repo
- Break existing REST API contracts without updating `docs/API.md`
