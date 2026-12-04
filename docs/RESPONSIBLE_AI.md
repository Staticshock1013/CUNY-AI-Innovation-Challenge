# Responsible AI

## Overview

This document describes the responsible AI principles applied to the CUNY AI Innovation Platform. It covers bias mitigation, fairness, privacy, transparency, and opt-out policy in accordance with IBM's AI Ethics guidelines.

---

## Principles

### 1. Transparency
- The platform discloses to students when AI is being used (e.g., "These clubs are recommended by AI")
- Recommendation reasons are surfaced to users: _"Recommended because you're interested in Technology"_
- The `BOB_PROMPT_LOG.md` documents all AI-assisted development decisions

### 2. Fairness & Bias Mitigation

**Risk**: Recommendation model may under-recommend clubs from underrepresented categories if training data is imbalanced.

**Mitigations**:
- Seed data includes clubs across all categories and campuses proportionally
- Recommendations are audited by category to ensure no single category dominates
- Cold-start users (new students) receive interest-based content filtering, not collaborative filtering, to avoid popularity bias
- Club diversity score is factored into ranking: `final_score = 0.7 * relevance + 0.3 * diversity_boost`

### 3. Privacy

**Data collected**:
| Data Type | Purpose | Retention |
|-----------|---------|-----------|
| Name, email | Account authentication | Until account deletion |
| Campus, interests | Personalized recommendations | Until account deletion |
| RSVP history | Improving recommendations | 1 year rolling |
| Flyer images | OCR extraction only | Deleted after extraction |
| Event engagement | Club analytics | Aggregated, no PII |

**Principles**:
- No student data is sold or shared with third parties
- Flyer images are processed ephemerally and not stored
- All PII is encrypted at rest (AES-256)
- Students can delete their account and all associated data at any time

### 4. Human Oversight
- Flyer extraction results are shown to the organizer **before** saving — humans confirm the extracted data
- Recommendations are advisory only — students choose what to join
- Admins can remove clubs or flag content without AI interference

### 5. Reliability & Safety
- AI service failures are caught and surfaced gracefully (no silent failures)
- If the recommendation service is unavailable, the system falls back to showing popular clubs
- If flyer extraction confidence is below 0.5, the form is returned empty with a warning, not auto-filled

### 6. Inclusivity
- UI meets WCAG 2.1 AA (see [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md))
- Recommendations support all 25 CUNY campuses equally
- Students can opt out of AI-powered features and browse manually

---

## Opt-Out Policy

Students may disable AI recommendations at any time:
- Navigate to **Settings → Privacy**
- Toggle **"AI-powered recommendations"** off
- When disabled, the club directory shows clubs sorted by newest, with no personalization

---

## Known Limitations

| Limitation | Impact | Status |
|-----------|--------|--------|
| Cold-start problem for new students | Lower recommendation quality on first login | Mitigated with interest-based fallback |
| OCR accuracy on hand-designed flyers | Some fields may extract incorrectly | Human review required before saving |
| Small training dataset (hackathon scope) | Model may overfit to popular categories | Addressed with diversity boost |

---

## References

- [IBM AI Ethics](https://www.ibm.com/artificial-intelligence/ethics)
- [IBM Fairness 360 Toolkit](https://aif360.mybluemix.net/)
- [IBM Equal Access Checker](https://www.ibm.com/able/toolkit/tools/)
