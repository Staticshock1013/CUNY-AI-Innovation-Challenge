# Rubric Mapping

This document maps the CUNY AI Innovation Challenge judging rubric criteria to specific evidence in this repository.

---

## Rubric Criteria & Evidence

### 1. Problem Identification & Impact (20 pts)

> Does the project address a clear, meaningful problem for CUNY students?

| Evidence | Location |
|----------|----------|
| Problem statement with student pain points | [PRD.md — Problem Statement](PRD.md#problem-statement) |
| Survey data: 70% of students don't know what clubs are available | [USER_RESEARCH.md — Key Survey Findings](USER_RESEARCH.md#key-survey-findings) |
| User personas showing real CUNY student needs | [USER_RESEARCH.md — User Personas](USER_RESEARCH.md#user-personas) |
| Competitive gap analysis | [USER_RESEARCH.md — Competitive Analysis](USER_RESEARCH.md#competitive-analysis) |

---

### 2. AI / Technology Innovation (25 pts)

> Does the project use AI in a meaningful, technically sound way?

| Feature | AI Technique | Location |
|---------|-------------|----------|
| Club recommendations | Collaborative filtering + content-based fallback | [ai-service/services/recommendations.py](../ai-service/services/recommendations.py) |
| Flyer extraction | OCR (pytesseract) + NLP entity extraction | [ai-service/services/flyer_extraction.py](../ai-service/services/flyer_extraction.py) |
| Scheduling assistant | Conflict detection + time slot suggestion | [ai-service/services/scheduling.py](../ai-service/services/scheduling.py) |
| Analytics engine | Engagement rate computation | [ai-service/services/analytics.py](../ai-service/services/analytics.py) |
| Architecture rationale | Why FastAPI + Spring Boot | [ARCHITECTURE.md — Technology Choices](ARCHITECTURE.md#technology-choices) |

---

### 3. User Experience & Design (20 pts)

> Is the UI accessible, intuitive, and well-designed?

| Evidence | Location |
|----------|----------|
| IBM Carbon Design System integration | [CARBON_INTEGRATION.md](CARBON_INTEGRATION.md) |
| WCAG 2.1 AA compliance approach | [DESIGN_SYSTEM.md — Accessibility](DESIGN_SYSTEM.md#accessibility) |
| Usability findings + fixes | [USER_RESEARCH.md — Usability Walkthrough Findings](USER_RESEARCH.md#usability-walkthrough-findings) |
| Carbon component inventory | [DESIGN_SYSTEM.md — Components](DESIGN_SYSTEM.md#components) |
| CUNY brand color tokens | [DESIGN_SYSTEM.md — Colors](DESIGN_SYSTEM.md#colors) |

---

### 4. Responsible AI & Ethics (15 pts)

> Does the project demonstrate awareness of AI risks and ethical considerations?

| Principle | Evidence | Location |
|-----------|---------|----------|
| Transparency | AI recommendations labelled as AI-generated; reason shown | [RESPONSIBLE_AI.md — Transparency](RESPONSIBLE_AI.md#1-transparency) |
| Bias mitigation | Diversity boost in ranking; proportional seed data | [RESPONSIBLE_AI.md — Fairness & Bias Mitigation](RESPONSIBLE_AI.md#2-fairness--bias-mitigation) |
| Privacy | Flyer images deleted after processing; no PII sold | [RESPONSIBLE_AI.md — Privacy](RESPONSIBLE_AI.md#3-privacy) |
| Human oversight | Organizer reviews extraction before saving | [RESPONSIBLE_AI.md — Human Oversight](RESPONSIBLE_AI.md#4-human-oversight) |
| Opt-out | Students can disable AI recommendations | [RESPONSIBLE_AI.md — Opt-Out Policy](RESPONSIBLE_AI.md#opt-out-policy) |
| Data provenance | All data sources documented | [DATA_SOURCES.md](DATA_SOURCES.md) |

---

### 5. Technical Implementation & Code Quality (10 pts)

> Is the code well-structured, documented, and maintainable?

| Evidence | Location |
|----------|----------|
| Project structure follows standard conventions | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Contributing guide + commit conventions | [CONTRIBUTING.md](../CONTRIBUTING.md) |
| CI pipeline (Java + Python) | [.github/workflows/ci.yml](../.github/workflows/ci.yml) |
| API contracts documented | [API_CONTRACTS.md](API_CONTRACTS.md) |
| Test strategy + test cases | [TEST_REPORT.md](TEST_REPORT.md) |
| Security controls | [SECURITY.md](SECURITY.md) |
| AI agent guidelines | [AGENTS.md](../AGENTS.md) |

---

### 6. Presentation & Demo (10 pts)

> Is the project clearly communicated in the demo?

| Evidence | Location |
|----------|----------|
| 5-minute demo script with Carbon UI callouts | [DEMO_SCRIPT.md](DEMO_SCRIPT.md) |
| README with quick start | [README.md](../README.md) |
| Bob prompt log for transparency | [BOB_PROMPT_LOG.md](BOB_PROMPT_LOG.md) |
| Implementation timeline | [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) |

---

## Summary Score Estimate

| Criterion | Max | Self-Assessment | Notes |
|-----------|-----|----------------|-------|
| Problem Identification | 20 | 18 | Strong user research; real CUNY pain points |
| AI Innovation | 25 | 21 | 4 AI features; collab filtering + OCR/NLP |
| UX & Design | 20 | 17 | Carbon DS; WCAG 2.1 AA; usability tested |
| Responsible AI | 15 | 14 | Comprehensive ethics coverage |
| Code Quality | 10 | 8 | CI, tests, docs, structure |
| Demo | 10 | 9 | Detailed script; live extraction demo |
| **Total** | **100** | **87** | |
