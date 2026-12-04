from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from datetime import datetime

from .schedule import evaluate_weekly


STOPWORDS = {
    "the", "and", "for", "with", "you", "your", "our", "are", "this", "that", "from",
    "have", "will", "can", "all", "about", "into", "their", "they", "them", "club",
    "clubs", "student", "students", "meeting", "meet", "join", "community", "learn",
    "new", "more", "who", "what", "when", "where", "why", "how", "not", "but", "its",
    "at", "on", "in", "to", "of", "a", "an", "is", "it", "as", "by", "or", "be",
    "build", "building", "project", "projects", "real", "people", "thing", "things",
}

SYNONYMS = {
    "coding": ["programming", "software", "developer", "technology", "computer", "python", "java"],
    "programming": ["coding", "software", "developer", "technology", "computer"],
    "software": ["coding", "programming", "technology", "engineering", "projects"],
    "ai": ["artificial", "intelligence", "machine", "learning", "ml", "data", "models", "research"],
    "ml": ["machine", "learning", "ai", "data", "models", "research"],
    "data": ["analytics", "machine", "learning", "science", "statistics", "research"],
    "finance": ["investing", "markets", "trading", "business", "economics", "money", "financial"],
    "investing": ["finance", "markets", "trading", "business", "economics"],
    "business": ["finance", "entrepreneurship", "leadership", "career", "markets"],
    "art": ["design", "creative", "photography", "visual", "drawing", "arts"],
    "design": ["creative", "art", "visual", "product", "ux", "photography"],
    "photography": ["photo", "camera", "visual", "art", "design", "creative"],
    "writing": ["media", "storytelling", "communication", "journalism", "content"],
    "debate": ["speaking", "communication", "culture", "public", "confidence"],
    "speaking": ["debate", "communication", "confidence", "public"],
    "health": ["wellness", "fitness", "mindfulness", "nutrition", "wellbeing", "mental"],
    "wellness": ["health", "fitness", "mindfulness", "nutrition", "wellbeing", "support"],
    "environment": ["sustainability", "climate", "green", "service", "community", "action"],
    "sustainability": ["environment", "climate", "green", "service", "community"],
    "women": ["mentorship", "technology", "career", "community", "allies"],
    "mentorship": ["career", "community", "support", "leadership", "women"],
    "build": ["create", "maker", "hands-on"], "project": ["team", "hackathon", "create"], "gaming": ["games", "esports", "technology", "community"],
    "music": ["arts", "creative", "performance", "culture"],
    "service": ["volunteer", "community", "social", "impact", "environment"],
}

CATEGORY_TERMS = {
    "Technology": ["coding", "programming", "software", "hackathon", "computer", "developer"],
    "AI/ML": ["ai", "machine", "learning", "data", "research", "models", "intelligence"],
    "Business": ["finance", "markets", "investing", "business", "trading", "career"],
    "Arts": ["photography", "design", "creative", "visual", "art"],
    "Culture": ["debate", "speaking", "culture", "communication"],
    "Health": ["wellness", "health", "fitness", "mindfulness"],
    "Service": ["service", "environment", "sustainability", "community", "volunteer"],
    "Sports": ["sports", "fitness", "team", "athletic"],
    "Gaming": ["gaming", "esports", "games"],
    "Other": [],
}


DISPLAY_LABELS = {
    "ai": "AI",
    "artificial": "AI",
    "intelligence": "AI",
    "ml": "machine learning",
    "machine": "machine learning",
    "learn": "machine learning",
    "data": "data",
    "computer": "computing",
    "comput": "computing",
    "computing": "computing",
    "software": "software",
    "program": "programming",
    "coding": "coding",
    "hackathon": "hackathons",
    "finance": "finance",
    "financial": "finance",
    "business": "business",
    "busines": "business",
    "economic": "economics",
    "invest": "investing",
    "trad": "trading",
    "market": "marketing",
    "photo": "photography",
    "photograph": "photography",
    "photography": "photography",
    "art": "the arts",
    "design": "design",
    "music": "music",
    "film": "film",
    "theater": "theater",
    "theatre": "theater",
    "writing": "writing",
    "writ": "writing",
    "book": "books",
    "anime": "anime",
    "gam": "gaming",
    "sport": "sports",
    "health": "health",
    "wellnes": "wellness",
    "fitness": "fitness",
    "fitnes": "fitness",
    "nurs": "nursing",
    "environment": "the environment",
    "sustainabil": "sustainability",
    "volunteer": "volunteering",
    "leadership": "leadership",
    "mentorship": "mentorship",
    "research": "research",
    "robotic": "robotics",
    "cybersecurity": "cybersecurity",
    "culture": "culture",
    "history": "history",
    "language": "languages",
    "psychology": "psychology",
    "science": "science",
    "engineer": "engineering",
    "community": None,
    "student": None,
    "technology": None,
}


def _display_labels(tokens) -> list[str]:
    labels: list[str] = []
    for token in sorted(tokens):
        label = DISPLAY_LABELS.get(token)
        if label and label not in labels:
            labels.append(label)
    return labels


def _human_list(items: list[str]) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return ", ".join(items[:-1]) + f", and {items[-1]}"


def _stem(word: str) -> str:
    for suffix in ("ing", "ers", "ies", "ed", "es", "s"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            return word[: -len(suffix)]
    return word


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    expanded: list[str] = []
    for word in words:
        if len(word) < 2 or word in STOPWORDS:
            continue
        word = _stem(word)
        expanded.append(word)
        for synonym in SYNONYMS.get(word, []):
            expanded.append(_stem(synonym))
    return expanded


def club_document(club) -> str:
    parts = [
        club.name,
        club.category,
        club.description,
        club.location,
        " ".join(term for term in CATEGORY_TERMS.get(club.category, [])),
    ]
    for announcement in club.announcements[:4]:
        parts.extend([announcement.title, announcement.body])
    for event in club.events[:5]:
        parts.extend([event.title, event.description, event.category])
    return " ".join(parts)


@dataclass
class Recommendation:
    club: object
    score: float
    percent: int
    reasons: list[str]
    factors: dict[str, float]
    schedule_label: str
    schedule_reason: str


def _cosine(counter_a: Counter, counter_b: Counter) -> float:
    if not counter_a or not counter_b:
        return 0.0
    common = set(counter_a) & set(counter_b)
    numerator = sum(counter_a[token] * counter_b[token] for token in common)
    denom_a = math.sqrt(sum(value * value for value in counter_a.values()))
    denom_b = math.sqrt(sum(value * value for value in counter_b.values()))
    if denom_a == 0 or denom_b == 0:
        return 0.0
    return numerator / (denom_a * denom_b)


def _interest_overlap(interest_tokens: set[str], document: Counter, club) -> float:
    if not interest_tokens:
        return 0.35
    document_tokens = set(document)
    overlap = interest_tokens & document_tokens
    category_words = set(tokenize(" ".join([club.category, *CATEGORY_TERMS.get(club.category, [])])))
    overlap |= interest_tokens & category_words
    return min(1.0, len(overlap) / max(3, len(interest_tokens)))


def _commitment_score(club, commitment: int) -> float:
    weekly_minutes = max(
        30, club.meeting_end.hour * 60 + club.meeting_end.minute
        - (club.meeting_start.hour * 60 + club.meeting_start.minute)
    )
    target_minutes = {1: 90, 2: 120, 3: 180, 4: 240, 5: 360}.get(commitment, 180)
    difference = abs(weekly_minutes - target_minutes)
    return max(0.15, 1.0 - difference / 300)


def _activity_score(club, now: datetime | None = None) -> float:
    now = now or datetime.now()
    upcoming = sum(1 for event in club.events if event.end_at >= now)
    members = club.member_count
    return min(1.0, 0.25 + min(members, 20) / 40 + min(upcoming, 4) / 8)


def recommend_for_user(user, clubs, top_n: int = 6, now: datetime | None = None) -> list[Recommendation]:
    preferences = user.preferences
    interest_text = ""
    commitment = 3
    windows = []
    if preferences:
        interest_text = f"{preferences.interests} {preferences.free_text}"
        commitment = preferences.commitment
        windows = preferences.availability_windows
    interest_tokens = set(tokenize(interest_text))
    documents = {club.id: Counter(tokenize(club_document(club))) for club in clubs}
    if documents:
        df = Counter()
        for counter in documents.values():
            df.update(set(counter))
        total = len(documents)
        idf = {token: math.log((1 + total) / (1 + count)) + 1 for token, count in df.items()}
        vectors = {
            club_id: Counter({token: count * idf.get(token, 1) for token, count in counter.items()})
            for club_id, counter in documents.items()
        }
    else:
        vectors = {}

    query = Counter(tokenize(interest_text))
    if query and vectors:
        total = len(vectors)
        df = Counter()
        for counter in vectors.values():
            df.update(set(counter))
        idf = {token: math.log((1 + total) / (1 + count)) + 1 for token, count in df.items()}
        query_vector = Counter({token: count * idf.get(token, 1) for token, count in query.items()})
    else:
        query_vector = Counter()

    results: list[Recommendation] = []
    for club in clubs:
        document = documents.get(club.id, Counter())
        semantic = _cosine(query_vector, vectors.get(club.id, Counter())) if query_vector else 0.0
        interest = _interest_overlap(interest_tokens, document, club)
        schedule = evaluate_weekly(club.meeting_day, club.meeting_start, club.meeting_end, windows)
        commitment_score = _commitment_score(club, commitment)
        activity = _activity_score(club, now)

        score = (
            semantic * 0.4
            + interest * 0.25
            + schedule.score * 0.2
            + commitment_score * 0.10
            + activity * 0.05
        )
        score = max(0.05, min(0.99, score))
        reasons: list[str] = []

        display_labels = _display_labels(interest_tokens & set(document))
        if display_labels:
            readable = _human_list(display_labels[:4])
            reasons.append(f"Matches your interests in {readable}.")
        elif query and semantic > 0.15:
            reasons.append("The club's description and activities are semantically close to your interests.")
        else:
            reasons.append(
                f"Explore communities in {club.category} to see whether this club fits your goals."
            )

        if schedule.status == "FIT":
            reasons.append(f"Meets {club.meeting_label}, which fits inside your availability.")
        elif schedule.status == "PARTIAL":
            minutes_label = "minute" if schedule.conflict_minutes == 1 else "minutes"
            reasons.append(
                f"Meets {club.meeting_label}; {schedule.conflict_minutes} {minutes_label} fall outside your availability."
            )
        elif schedule.status == "NOT_SET":
            reasons.append("Add your availability to improve your schedule match.")
        else:
            reasons.append(f"Meets {club.meeting_label}, outside your saved availability.")

        hours = max(
            1,
            round(
                (
                    club.meeting_end.hour * 60
                    + club.meeting_end.minute
                    - club.meeting_start.hour * 60
                    - club.meeting_start.minute
                )
                / 60
            ),
        )
        hour_label = "hour" if hours == 1 else "hours"
        reasons.append(f"Weekly time commitment is about {hours} {hour_label}.")

        results.append(
            Recommendation(
                club=club,
                score=round(score, 3),
                percent=max(5, min(99, round(score * 100))),
                reasons=reasons[:3],
                factors={
                    "Semantic match": round(semantic * 100),
                    "Interest overlap": round(interest * 100),
                    "Schedule fit": round(schedule.score * 100),
                    "Commitment fit": round(commitment_score * 100),
                    "Club activity": round(activity * 100),
                },
                schedule_label=schedule.label,
                schedule_reason=schedule.reason,
            )
        )
    results.sort(key=lambda item: item.score, reverse=True)
    if results:
        minimum = min(item.score for item in results)
        maximum = max(item.score for item in results)
        spread = maximum - minimum
        for item in results:
            if spread > 0:
                relative = ((item.score - minimum) / spread) ** 0.4
                item.percent = max(18, min(97, round((0.2 + relative * 0.77) * 100)))
            else:
                item.percent = max(18, min(97, round(item.score * 100)))
    return results[:top_n]
