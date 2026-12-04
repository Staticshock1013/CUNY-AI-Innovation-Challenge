# Product Requirements Document (PRD)

## Product: CUNY AI Club & Event Discovery Platform

**Version**: 1.1  
**Status**: Active  
**Last Updated**: December 2026

---

## Problem Statement

CUNY students struggle to discover clubs and events that match their interests. Club information is scattered across emails, flyers, and multiple websites, leading to low engagement and missed opportunities for community building.

## Goals

1. Surface relevant clubs and events to students based on their academic and personal interests
2. Automate event data extraction from flyers using AI (OCR + NLP)
3. Help students manage scheduling conflicts with an AI scheduling assistant
4. Provide club organizers with actionable engagement analytics

## Users

| User Type | Description |
|-----------|-------------|
| Student | Browses and joins clubs, discovers events, manages calendar |
| Club Organizer | Posts events, uploads flyers, views analytics dashboard |
| Admin | Manages platform users, clubs, and content moderation |

## Core Features

### MVP (Phase 1)
- [x] Student registration and profile setup (interests, major, campus)
- [x] Club directory with search and category filter
- [x] AI-powered personalized club recommendations
- [x] Event flyer upload with automatic detail extraction
- [x] Carbon Design System UI components

### Phase 2
- [ ] Calendar integration and scheduling assistant
- [ ] Push/email notifications for recommended events
- [ ] Analytics dashboard for club organizers
- [ ] Multi-campus support across all CUNY colleges

### Phase 3
- [ ] Native mobile app (iOS/Android)
- [ ] Club chat and messaging
- [ ] Event attendance verification (QR code check-in)

## Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-01 | Students can register with CUNY email | P0 |
| FR-02 | System recommends clubs on first login | P0 |
| FR-03 | Flyer upload returns extracted event fields in < 5 seconds | P0 |
| FR-04 | Students can RSVP to events | P1 |
| FR-05 | Organizers can view RSVP counts and engagement rate | P1 |
| FR-06 | Scheduling assistant detects time conflicts | P1 |
| FR-07 | Admin can approve or remove club listings | P2 |

## Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-01 | Page load < 2 seconds on 4G |
| NFR-02 | AI service response < 3 seconds |
| NFR-03 | WCAG 2.1 AA accessibility compliance |
| NFR-04 | No PII stored without explicit consent |
| NFR-05 | All API endpoints require authentication |

## Success Metrics

- 30% of active students receive at least one club recommendation per week
- Flyer extraction field accuracy ≥ 85%
- Student-to-club engagement rate increases by 20% over baseline
- NPS score ≥ 40 after first semester

## Out of Scope

- Payment processing or ticketing
- Video streaming
- Integration with CUNY CUNYfirst system (future phase)
