# User Research

## Overview

This document summarizes the user research conducted to inform the design and feature prioritization of the CUNY AI Innovation Platform.

---

## Research Methods

| Method | Participants | When |
|--------|-------------|------|
| Informal interviews | 5 CUNY students (BMCC) | Pre-hackathon |
| Survey (Google Form) | 23 CUNY students across 4 campuses | Pre-hackathon |
| Competitive analysis | 3 existing club platforms | Pre-hackathon |
| Usability walkthrough | 3 students (prototype) | Hackathon Week 2 |

---

## Key Survey Findings

**Q: How do you currently find out about clubs at your campus?**

| Channel | % of respondents |
|---------|-----------------|
| Word of mouth / friends | 61% |
| Club fair (once a year) | 52% |
| Email newsletter | 35% |
| Campus website | 28% |
| Social media | 48% |

**Insight**: Most discovery is passive and social — students miss clubs because they're never exposed to them.

---

**Q: What stops you from joining more clubs?**

| Barrier | % of respondents |
|---------|-----------------|
| Don't know what's available | 70% |
| Scheduling conflicts | 57% |
| Don't know if the club matches my interests | 48% |
| Hard to find meeting times/locations | 39% |

**Insight**: Discovery and scheduling are the two biggest barriers — directly addressed by our recommendation and scheduling features.

---

**Q: Would you use an app that recommends clubs based on your interests?**

- 83% said **Yes** or **Probably**
- 11% said **Maybe**
- 6% said **No**

---

## User Personas

### Persona 1 — The Overwhelmed Freshman

**Name**: Jordan, 18  
**Campus**: BMCC  
**Major**: Computer Science  
**Goal**: Find a coding or gaming club; make friends in first semester  
**Pain points**:
- Doesn't know what clubs exist
- Missed club fair because of class schedule
- Overwhelmed by generic "see all clubs" lists

**How the platform helps**: Personalized recommendations based on declared interests (Technology, Gaming) on day one.

---

### Persona 2 — The Busy Transfer Student

**Name**: Maria, 22  
**Campus**: Hunter College  
**Major**: Business Administration  
**Goal**: Stay involved but has a tight schedule (part-time job + classes)  
**Pain points**:
- Knows clubs exist but can't figure out if events fit her schedule
- Doesn't want to RSVP and then realize there's a conflict

**How the platform helps**: Scheduling assistant shows conflicts before she RSVPs.

---

### Persona 3 — The Club Organizer

**Name**: Devin, 21  
**Campus**: Brooklyn College  
**Role**: President of the Entrepreneurship Club  
**Goal**: Grow club membership; understand what events drive engagement  
**Pain points**:
- Spends 30 minutes manually typing event details from a flyer into 3 different platforms
- No visibility into which events attract the most interest

**How the platform helps**: Flyer upload auto-fills event details; analytics dashboard shows engagement per event.

---

## Competitive Analysis

| Platform | Strengths | Weaknesses |
|---------|-----------|-----------|
| CampusGroups | Feature-rich, used at some CUNYs | Cluttered UI, no AI personalization |
| Handshake | Good career events | Not focused on student clubs |
| Facebook Groups | Familiar interface | Fragmented; students don't check regularly |

**Gap identified**: No existing platform offers AI-powered club recommendations + flyer extraction for CUNY students.

---

## Usability Walkthrough Findings

Tested with 3 students on a Figma prototype:

| Finding | Severity | Action Taken |
|---------|---------|--------------|
| "Join" button on club card was not visible enough | Medium | Increased button contrast; moved to card footer |
| Students didn't understand what "AI recommendations" meant | Low | Added tooltip: _"Clubs suggested based on your interests"_ |
| Flyer upload drop zone was not obvious | Medium | Added dashed border + "Drag & drop or click to upload" label |
| Students wanted to see club meeting schedule upfront | Low | Added recurring meeting time to club card subtitle |
