# Responsible AI

## Overview

CUNY ClubHub applies responsible AI principles to local OCR flyer extraction, semantic recommendations, schedule compatibility, and club analytics. No external AI provider is required for the core experience.

## 1. Transparency

- Recommendations display a match percentage, structured reasons, and factor scores.
- Flyer extraction shows per-field confidence and raw OCR text.
- The officer must review and confirm extracted details before publishing.
- The UI labels AI-assisted features and simulated notifications.

## 2. Fairness and bias

- Recommendations use the user's stated interests, text, and availability rather than popularity alone.
- Club documents include descriptions, announcements, and events rather than only member counts.
- The interest taxonomy includes categories across technology, arts, business, culture, health, service, and more.
- Recommendation explanations expose which factors contributed to a result.
- The engine is deterministic and testable; there is no hidden training pipeline.

## 3. Privacy

| Data | Purpose | Storage |
|---|---|---|
| Username, display name | Account identity | SQLite |
| Password | Authentication | Hashed with Werkzeug |
| Interests, availability | Recommendations and schedule fit | SQLite |
| Selected CUNY college | Campus filtering | SQLite |
| Optional phone | SMS preference/validation | SQLite (simulated delivery only) |
| Optional calendar email | Event calendar records | SQLite (simulated delivery only) |
| Uploaded flyer | OCR/review | Local `instance/uploads`, excluded from git |
| RSVP/membership data | Club features/analytics | SQLite |

- No data is sold or shared with third parties.
- No real SMS or email is sent by default.
- Uploaded files are only accessible to the owning officer through authenticated preview routes.
- Users can use the app without enabling SMS or calendar email.
- A production deployment should add retention policies and deletion tooling.

## 4. Human oversight

- Flyer extraction is a **draft**, never auto-published.
- Low-confidence fields are highlighted.
- Officers can correct all fields or discard the extraction.
- Recommendations are advisory; members choose whether to join.
- Officers can remove members and manage club content.

## 5. Reliability and fallback

- If Tesseract is unavailable or OCR fails, the officer receives an error and can use manual event creation.
- Recommendation logic runs locally; there is no external AI service to fail.
- Google Calendar links and ICS files are generated locally.
- Simulated SMS/email is the default so demos work without provider credentials.
- The Twilio adapter is optional and isolated behind a sender interface.

## 6. Accessibility and inclusive design

- Semantic forms, labels, focus states, and inline errors.
- Keyboard navigation for modals, menus, and mobile navigation.
- Reduced-motion support and contrast-conscious colors.
- Responsive layout for desktop and mobile.
- Notifications include text labels and icons, not color-only meaning.

## 7. Limitations

- OCR accuracy varies with flyer design; human review is required.
- Interest synonyms are curated, not learned from large corpora.
- Simulated delivery is not a guarantee of real-world delivery.
- No automated moderation of user-created club names/descriptions yet.
- No production privacy policy, retention automation, or encryption-at-rest layer is included in the demo.
