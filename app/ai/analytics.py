from __future__ import annotations

from datetime import datetime, timedelta


def club_health(club, now: datetime | None = None) -> dict:
    now = now or datetime.now()
    upcoming = [event for event in club.events if event.end_at >= now]
    recent = [event for event in club.events if event.end_at < now][-4:]
    total_rsvps = sum(event.rsvp_count for event in club.events)
    avg_rsvps = total_rsvps / max(1, len(club.events))
    recent_announcements = sum(
        1 for announcement in club.announcements if announcement.created_at >= now - timedelta(days=45)
    )
    member_score = min(40, club.member_count * 4)
    event_score = min(25, len(upcoming) * 7)
    rsvp_score = min(20, avg_rsvps * 4)
    announcement_score = min(15, recent_announcements * 5)
    score = round(member_score + event_score + rsvp_score + announcement_score)
    if score >= 70:
        label = "Thriving"
        tone = "success"
    elif score >= 40:
        label = "Active"
        tone = "info"
    else:
        label = "Needs momentum"
        tone = "warning"

    insights = []
    if len(upcoming) == 0:
        insights.append("No upcoming events — schedule one to keep momentum.")
    else:
        insights.append(f"{len(upcoming)} upcoming event{'s' if len(upcoming) != 1 else ''} on the calendar.")
    if club.member_count < 5:
        insights.append("Membership is small; a recruitment push could help.")
    if avg_rsvps < 3:
        insights.append("Average RSVPs are low; try reminders and clearer event descriptions.")
    if recent_announcements == 0:
        insights.append("No recent announcements; a short update can re-engage members.")
    if not insights:
        insights.append("Healthy engagement across events, announcements, and membership.")

    return {
        "club": club,
        "score": score,
        "label": label,
        "tone": tone,
        "upcoming_events": len(upcoming),
        "recent_events": len(recent),
        "member_count": club.member_count,
        "average_rsvps": round(avg_rsvps, 1),
        "announcements": len(club.announcements),
        "insights": insights[:3],
    }


def category_coverage(clubs) -> dict[str, int]:
    coverage: dict[str, int] = {}
    for club in clubs:
        coverage[club.category] = coverage.get(club.category, 0) + 1
    return dict(sorted(coverage.items(), key=lambda item: item[1], reverse=True))
