# API Contracts

All API contracts are versioned. Current version: **v1**.

Base URLs:
- Backend (public): `http://localhost:8080`
- AI Service (internal): `http://localhost:8000`

Authentication: session cookie (`JSESSIONID`) set at login. All endpoints except `/auth/**` require an active session.

---

## Backend REST API

### Auth

#### `POST /auth/register`
Register a new student account.

**Request**
```json
{
  "name": "string",
  "email": "string (CUNY email)",
  "password": "string (min 8 chars)",
  "campus": "string",
  "interests": ["string"]
}
```

**Response `201 Created`**
```json
{ "studentId": "uuid", "name": "string", "email": "string" }
```

**Errors**: `400` invalid fields, `409` email already registered

---

#### `POST /auth/login`
Authenticate and set session cookie.

**Request**
```json
{ "email": "string", "password": "string" }
```

**Response `200 OK`** — sets `JSESSIONID` cookie

**Errors**: `401` invalid credentials

---

#### `POST /auth/logout`
Invalidate the current session.

**Response `204 No Content`**

---

### Students

#### `GET /api/v1/students/me`
Get the authenticated student's profile.

**Response `200 OK`**
```json
{
  "studentId": "uuid",
  "name": "string",
  "email": "string",
  "campus": "string",
  "interests": ["string"],
  "joinedClubs": ["uuid"]
}
```

---

#### `PATCH /api/v1/students/me`
Update profile interests or campus.

**Request** (partial update)
```json
{ "interests": ["string"], "campus": "string" }
```

**Response `200 OK`** — returns updated profile

---

### Clubs

#### `GET /api/v1/clubs`
List all clubs. Supports query params: `?search=string`, `?category=string`, `?campus=string`.

**Response `200 OK`**
```json
[
  {
    "clubId": "uuid",
    "name": "string",
    "description": "string",
    "category": "string",
    "campus": "string",
    "memberCount": 0
  }
]
```

---

#### `GET /api/v1/clubs/{clubId}`
Get a single club's full details.

**Response `200 OK`** — club object + upcoming events

**Errors**: `404` club not found

---

#### `POST /api/v1/clubs/{clubId}/join`
Join a club.

**Response `200 OK`**

**Errors**: `409` already a member

---

### Events

#### `GET /api/v1/events`
List upcoming events. Supports `?clubId=uuid`, `?campus=string`.

**Response `200 OK`**
```json
[
  {
    "eventId": "uuid",
    "title": "string",
    "date": "ISO 8601",
    "location": "string",
    "description": "string",
    "clubId": "uuid",
    "rsvpCount": 0
  }
]
```

---

#### `POST /api/v1/events/{eventId}/rsvp`
RSVP to an event.

**Response `200 OK`**

**Errors**: `409` already RSVPed

---

#### `POST /api/v1/events/flyer`
Upload an event flyer for AI extraction. Returns pre-filled event fields.

**Request**: `multipart/form-data` with field `file` (image/jpeg or image/png, max 5MB)

**Response `200 OK`**
```json
{
  "title": "string",
  "date": "ISO 8601 or null",
  "location": "string",
  "description": "string",
  "confidence": 0.0
}
```

**Errors**: `400` unsupported file type, `422` extraction failed

---

### Analytics (Organizer only)

#### `GET /api/v1/clubs/{clubId}/analytics`
Get engagement analytics for a club.

**Response `200 OK`**
```json
{
  "clubId": "uuid",
  "views": 0,
  "rsvps": 0,
  "memberCount": 0,
  "engagementRate": 0.0,
  "topEvents": [{ "eventId": "uuid", "title": "string", "rsvps": 0 }]
}
```

**Errors**: `403` not an organizer of this club

---

## AI Service Internal API

Base: `http://localhost:8000/api/v1/ai`

### `POST /recommendations`
Return personalized club recommendations.

**Request**
```json
{ "studentId": "uuid", "interests": ["string"], "topN": 10 }
```

**Response `200 OK`**
```json
{
  "recommendations": [
    { "clubId": "uuid", "score": 0.0, "reason": "string" }
  ]
}
```

---

### `POST /flyer`
Extract event details from an uploaded flyer image.

**Request**: `multipart/form-data` with field `file`

**Response `200 OK`**
```json
{
  "title": "string",
  "date": "ISO 8601 or null",
  "location": "string",
  "description": "string",
  "confidence": 0.0,
  "raw_text": "string"
}
```

---

### `POST /schedule`
Detect conflicts and suggest available times.

**Request**
```json
{
  "studentId": "uuid",
  "existingEvents": [
    { "start": "ISO 8601", "end": "ISO 8601", "title": "string" }
  ],
  "targetEvent": { "start": "ISO 8601", "end": "ISO 8601" }
}
```

**Response `200 OK`**
```json
{
  "hasConflict": false,
  "conflictingEvent": null,
  "suggestedSlots": [
    { "start": "ISO 8601", "end": "ISO 8601" }
  ]
}
```

---

### `GET /analytics/{clubId}`
Return computed engagement metrics.

**Response `200 OK`**
```json
{
  "clubId": "uuid",
  "views": 0,
  "rsvps": 0,
  "engagementRate": 0.0
}
```

---

## Error Response Shape

All errors follow this format:

```json
{
  "status": 400,
  "error": "Bad Request",
  "message": "Human-readable description",
  "path": "/api/v1/..."
}
```
