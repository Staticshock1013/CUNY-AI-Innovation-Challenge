from flask import Blueprint, render_template, redirect, url_for, request, session
from app.data import CURRENT_USER

auth = Blueprint("auth", __name__)

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = CURRENT_USER
        return redirect(url_for("main.index"))
    return render_template("login.html")

@auth.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))

@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "Student")
        initials = "".join(p[0].upper() for p in name.split()[:2])
        user = {**CURRENT_USER, "name": name, "initials": initials,
                "campus": request.form.get("campus", "BMCC"),
                "joined_clubs": [], "rsvped_events": []}
        session["user"] = user
        return redirect(url_for("main.index"))
    return render_template("register.html")
