from flask import Blueprint, render_template, session, redirect, url_for, flash
from app.data import CLUBS, EVENTS, NOTIFICATIONS, CURRENT_USER

main = Blueprint("main", __name__)

@main.route("/")
def index():
    user = session.get("user", CURRENT_USER)
    recommended = sorted(CLUBS, key=lambda c: c["match"], reverse=True)[:3]
    upcoming = [e for e in EVENTS if not e["overlap"]][:2] + [e for e in EVENTS if e["overlap"]][:1]
    unread_count = sum(1 for n in NOTIFICATIONS if not n["read"])
    return render_template(
        "index.html",
        user=user,
        recommended=recommended,
        upcoming=EVENTS[:3],
        notifications=NOTIFICATIONS,
        unread_count=unread_count,
        all_clubs_count=len(CLUBS),
    )

@main.route("/discover")
def discover():
    user = session.get("user", CURRENT_USER)
    recommended = sorted(CLUBS, key=lambda c: c["match"], reverse=True)
    return render_template("discover.html", user=user, clubs=recommended, notifications=NOTIFICATIONS,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@main.route("/notifications")
def notifications():
    user = session.get("user", CURRENT_USER)
    return render_template("notifications.html", user=user, notifications=NOTIFICATIONS,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@main.route("/involvement")
def involvement():
    user = session.get("user", CURRENT_USER)
    my_clubs = [c for c in CLUBS if c["id"] in user.get("joined_clubs", [])]
    return render_template("involvement.html", user=user, clubs=my_clubs,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@main.route("/officer-tools")
def officer_tools():
    user = session.get("user", CURRENT_USER)
    if not user.get("is_officer"):
        flash("Officer Tools are only available to club officers.", "error")
        return redirect(url_for("main.index"))
    return render_template("officer_tools.html", user=user,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@main.route("/settings")
def settings():
    user = session.get("user", CURRENT_USER)
    return render_template("settings.html", user=user,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))
