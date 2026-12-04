from __future__ import annotations

from datetime import datetime, time, timedelta

from .extensions import db
from .models import (
    ROLE_MEMBER,
    ROLE_OFFICER,
    Announcement,
    AvailabilityWindow,
    Club,
    Event,
    EventRsvp,
    Membership,
    Notification,
    NotificationPreference,
    User,
    UserPreference,
)


CLUB_DATA = [
    {
        "name": "Computer Science Club",
        "category": "Technology",
        "campus": "BMCC",
        "description": (
            "Build real projects, explore software engineering, prepare for hackathons, "
            "and meet students who love coding, product building, and computer science."
        ),
        "meeting_day": 2,
        "meeting_start": time(18, 0),
        "meeting_end": time(20, 0),
        "location": "N-402 (Science Building)",
        "contact_email": "csclub@bmcc.cuny.edu",
        "emoji": "💻",
        "accent": "#2563eb",
        "image": "images/club-cs.svg",
    },
    {
        "name": "AI Innovation Society",
        "category": "AI/ML",
        "campus": "BMCC",
        "description": (
            "A community for machine learning, generative AI, data science, research, "
            "and responsible AI. Weekly demos, reading groups, and innovation challenges."
        ),
        "meeting_day": 3,
        "meeting_start": time(17, 30),
        "meeting_end": time(19, 30),
        "location": "N-610 (Fiterman Hall)",
        "contact_email": "ai@bmcc.cuny.edu",
        "emoji": "🧠",
        "accent": "#7c3aed",
        "image": "images/club-ai.svg",
    },
    {
        "name": "Finance & Investment Club",
        "category": "Business",
        "campus": "BMCC",
        "description": (
            "Markets, investing, personal finance, trading simulations, and career "
            "readiness for students interested in business and financial analysis."
        ),
        "meeting_day": 4,
        "meeting_start": time(15, 0),
        "meeting_end": time(16, 30),
        "location": "S-510 (Library)",
        "contact_email": "finance@bmcc.cuny.edu",
        "emoji": "📈",
        "accent": "#059669",
        "image": "images/club-finance.svg",
    },
    {
        "name": "Photography Society",
        "category": "Arts",
        "campus": "BMCC",
        "description": (
            "Photography walks, visual storytelling, photo critiques, and creative "
            "community for beginners and experienced photographers."
        ),
        "meeting_day": 6,
        "meeting_start": time(11, 0),
        "meeting_end": time(13, 0),
        "location": "Meet at Fiterman lobby",
        "contact_email": "photo@bmcc.cuny.edu",
        "emoji": "📷",
        "accent": "#db2777",
        "image": "images/club-photo.svg",
    },
    {
        "name": "Debate & Public Speaking",
        "category": "Culture",
        "campus": "BMCC",
        "description": (
            "Practice public speaking, debate current issues, build confidence, and "
            "compete in friendly campus debates. Welcoming to all experience levels."
        ),
        "meeting_day": 1,
        "meeting_start": time(17, 0),
        "meeting_end": time(19, 0),
        "location": "S-220",
        "contact_email": "debate@bmcc.cuny.edu",
        "emoji": "🎤",
        "accent": "#d97706",
        "image": "images/club-debate.svg",
    },
    {
        "name": "Health & Wellness Collective",
        "category": "Health",
        "campus": "BMCC",
        "description": (
            "Mindfulness, fitness, nutrition, peer support, and wellness workshops. "
            "A calm community focused on student wellbeing and healthy habits."
        ),
        "meeting_day": 5,
        "meeting_start": time(12, 0),
        "meeting_end": time(13, 30),
        "location": "Wellness Center",
        "contact_email": "wellness@bmcc.cuny.edu",
        "emoji": "🌿",
        "accent": "#0891b2",
        "image": "images/club-wellness.svg",
    },
    {
        "name": "Environmental Action Network",
        "category": "Service",
        "campus": "BMCC",
        "description": (
            "Sustainability projects, campus gardens, climate education, and community "
            "service. Turn environmental interests into visible campus impact."
        ),
        "meeting_day": 4,
        "meeting_start": time(18, 0),
        "meeting_end": time(19, 30),
        "location": "N-503",
        "contact_email": "green@bmcc.cuny.edu",
        "emoji": "🌱",
        "accent": "#16a34a",
        "image": "images/club-green.svg",
    },
    {
        "name": "Women in Tech",
        "category": "Technology",
        "campus": "BMCC",
        "description": (
            "Mentorship, technical workshops, career panels, and a supportive community "
            "for women and allies pursuing technology, design, and innovation."
        ),
        "meeting_day": 2,
        "meeting_start": time(16, 0),
        "meeting_end": time(17, 30),
        "location": "N-402",
        "contact_email": "wit@bmcc.cuny.edu",
        "emoji": "👩‍💻",
        "accent": "#9333ea",
        "image": "images/club-wit.svg",
    },
]


def _user(username: str, display_name: str, password: str, officer: bool = False) -> User:
    user = User(
        username=username,
        username_key=username.lower(),
        display_name=display_name,
    )
    user.set_password(password)
    db.session.add(user)
    db.session.flush()
    db.session.add(
        UserPreference(
            user_id=user.id,
            interests="Computer Science, AI/ML, Trading" if officer else "AI/ML, Design, Photography, Community",
            free_text=(
                "Building real projects, hackathons, and quantitative finance"
                if officer
                else "Creative technology, social impact, and meeting new people"
            ),
            commitment=4 if officer else 3,
            meeting_style="In person",
        )
    )
    db.session.add(
        NotificationPreference(
            user_id=user.id,
            sms_opt_in=True,
            phone="+12125550147" if officer else "+12125550188",
            calendar_email_opt_in=True,
            email=f"{username}@example.com",
            event_alerts=True,
            announcement_alerts=True,
        )
    )
    return user


def seed_demo(force: bool = False) -> bool:
    if db.session.query(User).count() > 0 and not force:
        return False
    if force:
        for table in reversed(db.metadata.sorted_tables):
            db.session.execute(table.delete())
        db.session.commit()

    officer = _user("officer", "Denzell R.", "Officer123!", officer=True)
    member = _user("member", "Maya Chen", "Member123!")
    jordan = _user("jordan", "Jordan Lee", "Member123!")
    priya = _user("priya", "Priya Patel", "Member123!")

    officer_pref = officer.preferences
    member_pref = member.preferences
    db.session.add_all(
        [
            AvailabilityWindow(preference_id=officer_pref.id, day_of_week=0, start_time=time(17, 0), end_time=time(22, 0)),
            AvailabilityWindow(preference_id=officer_pref.id, day_of_week=2, start_time=time(17, 0), end_time=time(22, 0)),
            AvailabilityWindow(preference_id=officer_pref.id, day_of_week=1, start_time=time(18, 0), end_time=time(21, 0)),
            AvailabilityWindow(preference_id=officer_pref.id, day_of_week=3, start_time=time(18, 0), end_time=time(21, 0)),
            AvailabilityWindow(preference_id=member_pref.id, day_of_week=1, start_time=time(16, 0), end_time=time(20, 0)),
            AvailabilityWindow(preference_id=member_pref.id, day_of_week=3, start_time=time(16, 0), end_time=time(20, 0)),
            AvailabilityWindow(preference_id=member_pref.id, day_of_week=5, start_time=time(10, 0), end_time=time(15, 0)),
        ]
    )

    clubs: list[Club] = []
    for data in CLUB_DATA:
        club = Club(created_by_id=officer.id, **data)
        db.session.add(club)
        clubs.append(club)
    db.session.flush()

    memberships = [
        (officer, clubs[0], ROLE_OFFICER),
        (officer, clubs[1], ROLE_OFFICER),
        (officer, clubs[2], ROLE_OFFICER),
        (member, clubs[0], ROLE_MEMBER),
        (member, clubs[1], ROLE_MEMBER),
        (member, clubs[3], ROLE_MEMBER),
        (jordan, clubs[0], ROLE_OFFICER),
        (jordan, clubs[4], ROLE_MEMBER),
        (priya, clubs[1], ROLE_MEMBER),
        (priya, clubs[5], ROLE_OFFICER),
        (priya, clubs[6], ROLE_MEMBER),
    ]
    for user, club, role in memberships:
        db.session.add(Membership(user_id=user.id, club_id=club.id, role=role))

    now = datetime.now().replace(minute=0, second=0, microsecond=0)
    event_specs = [
        (clubs[1], "BMCC AI Innovation Kickoff", 2, time(18, 0), time(20, 0), "P-610 (Fiterman Hall)", "AI/ML",
         "Kickoff session for BMCC's AI Innovation program. Learn about the challenges, meet mentors, and form teams."),
        (clubs[0], "Hackathon Prep: Project Ideation", 4, time(17, 0), time(19, 0), "N-402 (Science Building)", "Technology",
         "Bring an idea, find teammates, and turn a rough concept into a hackathon-ready project plan."),
        (clubs[2], "Finance Club: Market Outlook 2027", 5, time(15, 0), time(16, 30), "S-510 (Library)", "Business",
         "Student-led market outlook, investing frameworks, and a live trading simulation."),
        (clubs[3], "Golden Hour Photo Walk", 7, time(11, 0), time(13, 0), "Fiterman Hall Lobby", "Arts",
         "A guided photo walk through lower Manhattan. All cameras and phones welcome."),
        (clubs[4], "Debate Open Mic: Campus Life", 9, time(18, 0), time(20, 0), "S-220", "Culture",
         "Friendly debates on campus issues, followed by feedback and public-speaking practice."),
        (clubs[5], "Wellness Reset Fair", 12, time(12, 0), time(16, 0), "Wellness Center", "Health",
         "Mindfulness sessions, healthy snacks, fitness demos, and peer-support resources."),
    ]
    events: list[Event] = []
    for club, title, days, start, end, location, category, description in event_specs:
        day = now + timedelta(days=days)
        event = Event(
            club_id=club.id,
            title=title,
            description=description,
            start_at=datetime.combine(day.date(), start),
            end_at=datetime.combine(day.date(), end),
            location=location,
            category=category,
            created_by_id=officer.id,
        )
        db.session.add(event)
        events.append(event)
    db.session.flush()

    db.session.add_all(
        [
            EventRsvp(event_id=events[0].id, user_id=member.id),
            EventRsvp(event_id=events[1].id, user_id=member.id),
            EventRsvp(event_id=events[2].id, user_id=officer.id),
        ]
    )

    db.session.add_all(
        [
            Announcement(
                club_id=clubs[0].id,
                title="Hackathon teams are forming",
                body="Reply in the club chat if you're looking for a team or have an idea you want to pitch.",
                author_id=officer.id,
            ),
            Announcement(
                club_id=clubs[1].id,
                title="AI research reading group starts Friday",
                body="This week we're discussing retrieval-augmented generation and evaluation.",
                author_id=officer.id,
            ),
            Announcement(
                club_id=clubs[3].id,
                title="Photo walk moved to Saturday",
                body="Meet at the Fiterman lobby at 11 AM. Bring a charged camera or phone.",
                author_id=priya.id,
            ),
        ]
    )

    db.session.add_all(
        [
            Notification(
                user_id=member.id,
                club_id=clubs[0].id,
                event_id=events[1].id,
                kind="event",
                channel="IN_APP",
                title="Event reminder: Hackathon Prep",
                body="Hackathon Prep: Project Ideation starts in a few days at N-402.",
                status="SIMULATED",
            ),
            Notification(
                user_id=member.id,
                club_id=clubs[3].id,
                kind="announcement",
                channel="IN_APP",
                title="Photography Society posted an update",
                body="Photo walk moved to Saturday at 11 AM.",
                status="SIMULATED",
            ),
        ]
    )

    db.session.commit()
    return True
