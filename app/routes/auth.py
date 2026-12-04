from flask import Blueprint, render_template, redirect, url_for, request, session, flash
from app.data import CURRENT_USER, CLUBS, DEMO_ACCOUNTS

auth = Blueprint("auth", __name__)

# ── helpers ──────────────────────────────────────────────────────────────────

def _unread():
    from app.data import NOTIFICATIONS
    return sum(1 for n in NOTIFICATIONS if not n["read"])

# ── login / logout ────────────────────────────────────────────────────────────

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        account  = DEMO_ACCOUNTS.get(email)
        if account and account["password"] == password:
            # Strip internal password field before storing in session
            user = {k: v for k, v in account.items() if k != "password"}
            session["user"] = user
            if user.get("is_officer"):
                return redirect(url_for("main.officer_tools"))
            return redirect(url_for("main.index"))
        flash("Invalid email or password. Try a demo account below.", "error")
    return render_template("login.html")

@auth.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))

# ── STEP 1: basic account info ────────────────────────────────────────────────

@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name    = request.form.get("name", "").strip() or "Student"
        email   = request.form.get("email", "").strip()
        campus  = request.form.get("campus", "BMCC")
        initials = "".join(p[0].upper() for p in name.split()[:2])
        # Stash partial user in session, continue to role selection
        session["pending_user"] = {
            "name": name,
            "email": email,
            "campus": campus,
            "initials": initials,
        }
        return redirect(url_for("auth.choose_role"))
    return render_template("register.html")

# ── STEP 2: role decision tree ────────────────────────────────────────────────

@auth.route("/choose-role", methods=["GET", "POST"])
def choose_role():
    if "pending_user" not in session:
        return redirect(url_for("auth.register"))
    if request.method == "POST":
        role = request.form.get("role")
        if role not in ("officer", "member"):
            flash("Please choose a role to continue.", "error")
            return redirect(url_for("auth.choose_role"))
        session["pending_user"]["role_choice"] = role
        if role == "officer":
            return redirect(url_for("auth.officer_setup"))
        else:
            return redirect(url_for("auth.member_setup"))
    return render_template("choose_role.html",
                           pending=session["pending_user"],
                           unread_count=0)

# ── STEP 3a: officer setup ────────────────────────────────────────────────────

@auth.route("/officer-setup", methods=["GET", "POST"])
def officer_setup():
    pending = session.get("pending_user")
    if not pending or pending.get("role_choice") != "officer":
        return redirect(url_for("auth.choose_role"))
    if request.method == "POST":
        club_name   = request.form.get("club_name", "").strip()
        club_cat    = request.form.get("club_category", "Technology")
        club_desc   = request.form.get("club_description", "").strip()
        p = session["pending_user"]
        # Build full user object with officer role
        user = {
            "name": p["name"],
            "email": p["email"],
            "campus": p["campus"],
            "initials": p["initials"],
            "role": "Officer",
            "is_officer": True,
            "managed_club": {
                "name": club_name or f"{p['name'].split()[0]}'s Club",
                "category": club_cat,
                "description": club_desc,
            },
            "events_count": 0,
            "joined_clubs": [],
            "rsvped_events": [],
        }
        session.pop("pending_user", None)
        session["user"] = user
        flash(f"Welcome, {user['name']}! Your club has been created.", "success")
        return redirect(url_for("main.officer_tools"))
    return render_template("officer_setup.html",
                           pending=pending,
                           unread_count=0)

# ── STEP 3b: member setup — club search & join ────────────────────────────────

@auth.route("/member-setup", methods=["GET", "POST"])
def member_setup():
    pending = session.get("pending_user")
    if not pending or pending.get("role_choice") != "member":
        return redirect(url_for("auth.choose_role"))

    search   = request.args.get("search", "")
    category = request.args.get("category", "")
    clubs    = CLUBS
    if search:
        clubs = [c for c in clubs if search.lower() in c["name"].lower()
                 or any(search.lower() in t.lower() for t in c["tags"])]
    if category:
        clubs = [c for c in clubs if c["category"] == category]
    categories = sorted(set(c["category"] for c in CLUBS))

    if request.method == "POST":
        selected_ids = [int(i) for i in request.form.getlist("join_clubs")]
        p = session["pending_user"]
        user = {
            "name": p["name"],
            "email": p["email"],
            "campus": p["campus"],
            "initials": p["initials"],
            "role": "Student",
            "is_officer": False,
            "managed_club": None,
            "events_count": 18,
            "joined_clubs": selected_ids,
            "rsvped_events": [],
        }
        session.pop("pending_user", None)
        session["user"] = user
        joined_names = [c["name"] for c in CLUBS if c["id"] in selected_ids]
        msg = f"Welcome, {user['name']}! You joined {len(selected_ids)} club(s)." if selected_ids \
              else f"Welcome, {user['name']}! You can join clubs anytime from Discover."
        flash(msg, "success")
        return redirect(url_for("main.index"))

    return render_template("member_setup.html",
                           pending=pending,
                           clubs=clubs,
                           categories=categories,
                           selected_category=category,
                           search=search,
                           unread_count=0)
