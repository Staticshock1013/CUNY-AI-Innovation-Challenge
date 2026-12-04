# Security

## Overview

This document describes the security controls applied to the CUNY AI Innovation Platform, including authentication, authorization, data protection, secrets management, and known risks.

---

## Threat Model

| Threat | Vector | Control |
|--------|--------|---------|
| Unauthorized data access | Unauthenticated API calls | Spring Security session auth on all `/api/**` routes |
| Credential theft | Weak passwords | Min 8-char password enforced at registration |
| Session hijacking | Cookie theft | `HttpOnly`, `Secure`, `SameSite=Strict` cookie flags |
| SQL injection | Malformed query params | Spring Data JPA parameterized queries (no raw SQL) |
| Malicious file upload | Flyer endpoint | Mime-type validation, 5MB size limit, temp file cleanup |
| Secrets in source code | Committed `.env` | `.env` in `.gitignore`; `.env.example` with placeholders only |
| AI service exposed publicly | Direct calls to port 8000 | AI service bound to `localhost` only; not exposed externally |
| CSRF attacks | Form submissions | Spring Security CSRF token on all state-changing forms |
| XSS | Rendered user content | Thymeleaf auto-escapes all output by default |

---

## Authentication & Authorization

- **Authentication**: Spring Security form-based login; session stored server-side
- **Session cookie**: `JSESSIONID` with `HttpOnly=true`, `Secure=true` (in production), `SameSite=Strict`
- **Role-based access**:
  - `ROLE_STUDENT` — read clubs/events, RSVP, view own profile
  - `ROLE_ORGANIZER` — create events, upload flyers, view club analytics
  - `ROLE_ADMIN` — manage all users and clubs
- **Authorization**: Method-level `@PreAuthorize` annotations on service layer

---

## Data Protection

| Data | At Rest | In Transit |
|------|---------|-----------|
| Passwords | bcrypt (cost factor 12) | HTTPS only (production) |
| Student PII | PostgreSQL with encrypted tablespace | HTTPS |
| Flyer images | Stored in `/tmp`, deleted after extraction | HTTPS multipart |
| Session tokens | Server-side only; not in URL | HTTPS cookie |

---

## Secrets Management

- All secrets (DB credentials, API keys, `SECRET_KEY`) are injected via environment variables
- Local development: copy `.env.example` to `.env` and fill in values
- Production: use a secrets manager (e.g., AWS Secrets Manager, HashiCorp Vault)
- **Never commit `.env` to version control** — it is in `.gitignore`
- Rotate `OPENAI_API_KEY` immediately if accidentally committed

---

## File Upload Security

The `/api/v1/events/flyer` endpoint applies these controls:
1. Accept only `image/jpeg` and `image/png` MIME types
2. Reject files larger than 5MB
3. Write to a system temp directory (not the web root)
4. Delete temp file after AI processing completes
5. Return only structured JSON — the raw file is never served back

---

## Dependency Security

- Java dependencies: reviewed via Maven; `spring-boot-starter-parent` manages patched versions
- Python dependencies: pinned in `requirements.txt`; run `pip audit` before release
- GitHub Actions: uses pinned action versions (`@v4`) to prevent supply-chain attacks

---

## Incident Response (Hackathon Scope)

For this hackathon project:
- Rotate any leaked credentials immediately via the provider console
- Remove any accidentally committed secrets with `git filter-repo`
- File a GitHub issue tagged `security` for any discovered vulnerabilities

---

## Production Readiness Checklist (Future)

- [ ] Enable HTTPS (TLS certificate via Let's Encrypt or similar)
- [ ] Move session store to Redis for horizontal scaling
- [ ] Enable Spring Security audit logging
- [ ] Add rate limiting on auth endpoints
- [ ] Penetration test before launch
- [ ] GDPR/FERPA compliance review
