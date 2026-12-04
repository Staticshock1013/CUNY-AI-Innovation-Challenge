# Demo Script

**Event**: CUNY AI Innovation Challenge  
**Duration**: ~5 minutes  
**UI**: IBM Carbon Design System (g10 light theme)

---

## Setup Before Demo

- [ ] Application running: `./run.sh` (AI service on :8000, backend on :8080)
- [ ] Browser open to `http://localhost:8080`
- [ ] Database seeded with CUNY clubs and events
- [ ] Sample flyer ready: `data/sample_flyer.png`
- [ ] Two browser tabs open: Student view + Organizer view

---

## 1. Opening Hook (30 sec)

> "Every semester, thousands of CUNY students show up not knowing what clubs exist on their campus. The club fair happens once — if you miss it, you're on your own. We built the CUNY AI Club Hub to solve that."

Point to the Carbon header with CUNY branding:
> "This is built on IBM Carbon Design System — fully accessible, WCAG 2.1 AA compliant."

---

## 2. Student Onboarding (1 min)

1. Click **Register** in the top-right
2. Fill in: Name, CUNY email, campus (BMCC), select interests (Technology, Gaming)
3. Click **Create Account**
4. Land on the **Dashboard**

> "The moment a student tells us their interests, the AI gets to work. No browsing required."

---

## 3. AI Club Recommendations (1 min)

1. Point to the **"Recommended for You"** strip on the Dashboard (Carbon horizontal Tiles)
2. Hover over a club card — Carbon Tag shows category: `Technology`
3. Point to the recommendation reason badge: _"Because you're interested in Technology"_
4. Click **Join** on one club — Carbon `InlineNotification` confirms: "You've joined Coding Club!"

> "Our recommendation engine uses collaborative filtering — matching this student's interest profile against students who've engaged with similar clubs. For new students with no history, we fall back to interest-based content filtering to avoid cold-start bias."

---

## 4. Flyer Upload & AI Extraction (1.5 min)

1. Switch to **Organizer View** (second tab)
2. Navigate to **Upload Event Flyer**
3. Show the Carbon drop-zone component: dashed border, "Drag & drop or click to upload"
4. Upload `data/sample_flyer.png`
5. Carbon `InlineLoading` appears: _"Analyzing flyer..."_ (1–2 seconds)
6. Carbon `InlineNotification` (success): _"Extraction complete!"_
7. Show pre-filled form fields: Title, Date, Location, Description
8. Point to **Confidence: 92%**

> "Instead of manually retyping what's already on the flyer, our AI runs OCR to extract text, then an NLP pipeline identifies the event name, date, location, and description. The organizer just confirms and publishes."

> "If confidence drops below 50%, we don't auto-fill — we return the form empty with a warning, keeping a human in the loop."

---

## 5. Scheduling Assistant (30 sec)

1. Switch back to **Student View**
2. Find an event that overlaps with an existing calendar entry
3. Click **Add to My Calendar**
4. Carbon `Modal` appears: _"Conflict detected — you have 'CS101 Lab' at this time. Here are open slots: [Tuesday 4–5pm]"_

> "Students shouldn't have to mentally juggle their whole schedule. The assistant checks for conflicts instantly and suggests alternatives."

---

## 6. Analytics Dashboard (30 sec)

1. Switch back to **Organizer View**
2. Navigate to **My Club → Analytics**
3. Carbon `DataTable` shows: Views 142, RSVPs 38, Engagement Rate 26.8%
4. Bar chart shows top 3 events by RSVP count

> "Organizers finally get real data on what's working — not just a vague sense of 'people showed up.'"

---

## 7. Responsible AI Callout (20 sec)

> "A few things we're proud of on the responsible AI side:"
- "Recommendations are always labelled as AI-generated — no dark patterns"
- "Students can opt out of personalization in Settings"
- "Flyer images are deleted after extraction — we never store them"

Point to: `docs/RESPONSIBLE_AI.md` on screen if shown

---

## 8. Close (20 sec)

> "The CUNY AI Club Hub lowers the barrier for students to get involved and helps clubs grow their reach — built entirely on open-source tools and IBM Carbon. The full project structure, documentation, and responsible AI guidelines are all in our GitHub repo."

**[Open repo URL]**: `https://github.com/jamar712/cuny-ai-innovation-challenge`

**Questions?**
