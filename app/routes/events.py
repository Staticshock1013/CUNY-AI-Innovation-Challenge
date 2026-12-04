from flask import Blueprint, render_template, redirect, url_for, request, session
from app.data import EVENTS, CLUBS, NOTIFICATIONS, CURRENT_USER

events = Blueprint("events", __name__)

@events.route("/")
def index():
    user = session.get("user", CURRENT_USER)
    category = request.args.get("category", "")
    filtered = EVENTS
    if category:
        filtered = [e for e in filtered if e["category"] == category]
    categories = sorted(set(e["category"] for e in EVENTS))
    return render_template("events.html", user=user, events=filtered, categories=categories,
                           selected_category=category,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@events.route("/<int:event_id>")
def detail(event_id):
    user = session.get("user", CURRENT_USER)
    event = next((e for e in EVENTS if e["id"] == event_id), None)
    if not event:
        return redirect(url_for("events.index"))
    return render_template("event_detail.html", user=user, event=event,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@events.route("/<int:event_id>/rsvp", methods=["POST"])
def rsvp(event_id):
    user = session.get("user", CURRENT_USER)
    rsvped = list(user.get("rsvped_events", []))
    if event_id not in rsvped:
        rsvped.append(event_id)
    user["rsvped_events"] = rsvped
    session["user"] = user
    return redirect(request.referrer or url_for("events.index"))

@events.route("/flyer", methods=["GET", "POST"])
def flyer():
    user = session.get("user", CURRENT_USER)
    extracted = None
    if request.method == "POST" and "file" in request.files:
        extracted = {
            "title": "BMCC Hackathon",
            "date": "Dec 12, 2026",
            "time": "10:00 AM – 6:00 PM",
            "location": "N-402 (Science Building)",
            "category": "Technology",
            "confidence": 92,
        }
    return render_template("flyer.html", user=user, extracted=extracted,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))
