from flask import Blueprint, render_template, redirect, url_for, request, session
from app.data import CLUBS, NOTIFICATIONS, CURRENT_USER

clubs = Blueprint("clubs", __name__)

@clubs.route("/")
def index():
    user = session.get("user", CURRENT_USER)
    category = request.args.get("category", "")
    search = request.args.get("search", "")
    filtered = CLUBS
    if category:
        filtered = [c for c in filtered if c["category"] == category]
    if search:
        filtered = [c for c in filtered if search.lower() in c["name"].lower()]
    categories = sorted(set(c["category"] for c in CLUBS))
    return render_template("clubs.html", user=user, clubs=filtered, categories=categories,
                           selected_category=category, search=search,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@clubs.route("/<int:club_id>")
def detail(club_id):
    user = session.get("user", CURRENT_USER)
    club = next((c for c in CLUBS if c["id"] == club_id), None)
    if not club:
        return redirect(url_for("clubs.index"))
    return render_template("club_detail.html", user=user, club=club,
                           unread_count=sum(1 for n in NOTIFICATIONS if not n["read"]))

@clubs.route("/<int:club_id>/join", methods=["POST"])
def join(club_id):
    user = session.get("user", CURRENT_USER)
    joined = list(user.get("joined_clubs", []))
    if club_id not in joined:
        joined.append(club_id)
    user["joined_clubs"] = joined
    session["user"] = user
    return redirect(request.referrer or url_for("clubs.index"))
