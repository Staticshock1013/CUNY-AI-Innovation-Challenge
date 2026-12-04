# Data Sources

CUNY ClubHub is a demo application. All clubs, users, memberships, events, announcements, and notification records are fictional seed data created for the CUNY AI Innovation Challenge.

## Seed data

`app/seed.py` creates:

- Demo accounts: `officer`, `member`, `jordan`, `priya`
- Eight BMCC-focused clubs across Technology, AI/ML, Business, Arts, Culture, Health, and Service
- Memberships that demonstrate per-club Member/Officer roles
- Upcoming events with realistic dates/times/locations
- Announcements
- Notification examples
- Availability windows and interests for personalized recommendations

## Images

Club and campus artwork lives in `app/static/images/` and is locally generated SVG. No external image hotlinking is required.

## Flyer fixture

`tests/fixtures/sample_flyer.png` is a generated demo flyer used for OCR and the review flow. It is not real event data.

## AI logic

- `app/ai/recommend.py` uses a curated interest taxonomy and synonym map, not personal data.
- `app/ai/schedule.py` uses only the availability windows saved by the user.
- `app/ai/ocr.py` processes user-uploaded flyers locally with Tesseract.

No external dataset, paid API, or third-party analytics service is required.
