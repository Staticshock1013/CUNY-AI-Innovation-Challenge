# Data Sources

## Overview

This document inventories all data used by the CUNY AI Innovation Platform, including its provenance, format, and usage. This supports transparency requirements for the AI Innovation Challenge.

---

## Data Inventory

### 1. CUNY Club Seed Data

| Property | Value |
|----------|-------|
| **Source** | Manually curated from public CUNY campus club directories |
| **Format** | JSON (see `data/clubs.json`) |
| **Records** | ~50 clubs across 5 campuses (BMCC, CCNY, Brooklyn, Hunter, Queens) |
| **Fields** | `name`, `description`, `category`, `campus`, `contactEmail` |
| **License** | Public information — no copyright restriction |
| **Usage** | Seed database; used as recommendation model input |

**Categories included**: Technology, Arts & Culture, Sports, Social Justice, Academic, Health & Wellness, Business, Environment

---

### 2. CUNY Event Seed Data

| Property | Value |
|----------|-------|
| **Source** | Synthetic — generated based on real event types at CUNY campuses |
| **Format** | JSON (see `data/events.json`) |
| **Records** | ~100 upcoming events |
| **Fields** | `title`, `date`, `location`, `description`, `clubId` |
| **License** | Synthetic — no licensing restrictions |
| **Usage** | Seed database; demo scenarios |

---

### 3. Sample Flyer Image

| Property | Value |
|----------|-------|
| **Source** | Custom-designed flyer created for this project |
| **Format** | PNG (`data/sample_flyer.png`) |
| **License** | Original work — no copyright restrictions |
| **Usage** | Demo of flyer extraction feature; not used for model training |

---

### 4. Student Interest Taxonomy

| Property | Value |
|----------|-------|
| **Source** | Derived from CUNY student survey categories (public) |
| **Format** | Hardcoded enum in application |
| **Values** | Technology, Arts, Sports, Business, Social Justice, Health, Science, Humanities, Environment, Gaming |
| **Usage** | Student registration form; recommendation model input |

---

### 5. Recommendation Model Training Data

| Property | Value |
|----------|-------|
| **Source** | Synthetic — generated for hackathon scope |
| **Format** | In-memory during model training |
| **Records** | 500 synthetic student-club interaction records |
| **Privacy** | No real student data; fully synthetic |
| **Usage** | Train collaborative filtering model in `ai-service/services/recommendations.py` |

---

## Data NOT Used

The following data sources were considered and **explicitly excluded**:

| Source | Reason Excluded |
|--------|----------------|
| CUNYfirst student enrollment data | Requires institutional data access agreement — out of scope for hackathon |
| Social media scraped data | Privacy concerns; no consent mechanism |
| External event APIs (Eventbrite, Meetup) | Out of scope for MVP; possible Phase 2 integration |

---

## Data Storage

- Seed data loaded via Flyway migration scripts at application startup
- No real student PII is stored in development mode
- Flyer images are processed ephemerally and deleted after extraction
- All data at rest encrypted (see [SECURITY.md](SECURITY.md))

---

## Data Governance

- All seed data is reviewed for bias before inclusion (see [RESPONSIBLE_AI.md](RESPONSIBLE_AI.md))
- Student data deletion is supported via account deletion flow (FR requirement)
- Synthetic datasets are labelled clearly and never presented as real data
