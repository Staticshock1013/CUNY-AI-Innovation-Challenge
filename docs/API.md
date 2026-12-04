# API Reference

Base URL: `http://localhost:8080`

---

## Authentication

All endpoints (except `/auth/**`) require a session cookie set at login.

---

## Auth

### `POST /auth/register`
Register a new student.

**Body**
```json
{ "name": "string", "email": "string", "password": "string", "campus": "string" }
```

### `POST /auth/login`
Authenticate and start a session.

**Body**
```json
{ "email": "string", "password": "string" }
```

---

## Clubs

### `GET /api/clubs`
Returns all clubs. Supports `?search=` and `?category=` query params.

### `GET /api/clubs/{id}`
Returns a single club by ID.

---

## Events

### `GET /api/events`
Returns upcoming events. Supports `?clubId=` filter.

### `POST /api/events/flyer`
Upload an event flyer for AI extraction.

**Form data**: `file` (image/png or image/jpeg)

**Response**
```json
{
  "title": "string",
  "date": "ISO 8601 string",
  "location": "string",
  "description": "string"
}
```

---

## AI Endpoints (internal — called by backend only)

Base URL: `http://localhost:8000`

### `POST /api/ai/recommendations`
Returns personalized club recommendations.

**Body**
```json
{ "studentId": "string", "interests": ["string"] }
```

### `POST /api/ai/flyer`
Extracts event details from an uploaded image.

**Body**: multipart form with `file` field.

### `POST /api/ai/schedule`
Suggests available time slots given existing events.

**Body**
```json
{ "studentId": "string", "existingEvents": [{ "start": "ISO 8601", "end": "ISO 8601" }] }
```

### `GET /api/ai/analytics/{clubId}`
Returns engagement metrics for a club.
