# Test Report

## Overview

This document describes the testing strategy, test coverage targets, and test cases for the CUNY AI Innovation Platform.

**Status**: In Progress (Hackathon Scope — Phase 1 & 2 tests)

---

## Testing Strategy

| Layer | Approach | Tools |
|-------|---------|-------|
| Backend unit tests | Test service and repository layers in isolation | JUnit 5, Mockito |
| Backend integration tests | Test full Spring MVC controller + DB round trip | Spring Boot Test, H2 in-memory |
| AI service unit tests | Test each service function with mocked inputs | pytest |
| AI service integration tests | Test FastAPI endpoints end-to-end | pytest + httpx TestClient |
| Frontend smoke tests | Verify key pages render without errors | Spring MVC Test (MockMvc) |

---

## Coverage Targets

| Component | Target |
|-----------|--------|
| Java service layer | ≥ 80% line coverage |
| Java controller layer | ≥ 70% line coverage |
| Python AI services | ≥ 75% line coverage |
| Critical paths (auth, flyer, recommendations) | 100% happy path + at least 1 error case |

---

## Backend Test Cases

### Auth
| ID | Test | Expected |
|----|------|----------|
| AUTH-01 | Register with valid CUNY email | `201 Created`, student record in DB |
| AUTH-02 | Register with duplicate email | `409 Conflict` |
| AUTH-03 | Login with correct credentials | `200 OK`, session cookie set |
| AUTH-04 | Login with wrong password | `401 Unauthorized` |
| AUTH-05 | Access protected endpoint without session | `302 Redirect` to login |

### Clubs
| ID | Test | Expected |
|----|------|----------|
| CLUB-01 | `GET /api/v1/clubs` returns all clubs | `200 OK`, array |
| CLUB-02 | `GET /api/v1/clubs?search=coding` filters results | Returns only matching clubs |
| CLUB-03 | `GET /api/v1/clubs/{id}` for valid ID | `200 OK`, club object |
| CLUB-04 | `GET /api/v1/clubs/{id}` for unknown ID | `404 Not Found` |
| CLUB-05 | `POST /api/v1/clubs/{id}/join` | `200 OK`, membership created |
| CLUB-06 | Join same club twice | `409 Conflict` |

### Events
| ID | Test | Expected |
|----|------|----------|
| EVT-01 | `GET /api/v1/events` returns upcoming events | `200 OK`, array sorted by date |
| EVT-02 | `POST /api/v1/events/{id}/rsvp` | `200 OK`, RSVP record created |
| EVT-03 | Upload valid JPEG flyer | `200 OK`, extracted fields returned |
| EVT-04 | Upload oversized file (> 5MB) | `400 Bad Request` |
| EVT-05 | Upload non-image file | `400 Bad Request` |

---

## AI Service Test Cases

### Recommendations
| ID | Test | Expected |
|----|------|----------|
| REC-01 | Valid student + interests | Returns list of clubs with scores |
| REC-02 | Empty interests list | Returns popular clubs as fallback |
| REC-03 | Unknown studentId | Returns empty list (no error) |

### Flyer Extraction
| ID | Test | Expected |
|----|------|----------|
| FLY-01 | Clear text flyer image | Extracts title, date, location, description |
| FLY-02 | Stylized/decorative flyer | Returns low confidence score (< 0.5) |
| FLY-03 | Blank/corrupt image | Returns empty fields, confidence 0 |

### Scheduling
| ID | Test | Expected |
|----|------|----------|
| SCH-01 | No existing events | `hasConflict: false`, slots returned |
| SCH-02 | Target event overlaps existing | `hasConflict: true`, conflicting event named |
| SCH-03 | Adjacent events (no overlap) | `hasConflict: false` |

### Analytics
| ID | Test | Expected |
|----|------|----------|
| ANA-01 | Valid clubId | Returns views, rsvps, engagementRate |
| ANA-02 | Unknown clubId | Returns zeroed metrics |

---

## Running Tests

### Java
```bash
./mvnw test
# Coverage report: target/site/jacoco/index.html
```

### Python
```bash
cd ai-service
pytest tests/ -v --cov=services --cov-report=term-missing
```

---

## Known Issues

| Issue | Severity | Status |
|-------|---------|--------|
| Flyer extraction accuracy on hand-designed flyers is ~65% | Medium | In progress — adding image pre-processing |
| Recommendation model returns identical results for all users (stub) | High | Blocked on training data — using content-filter fallback |
