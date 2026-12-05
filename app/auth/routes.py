from __future__ import annotations

from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from sqlalchemy import select

from ..extensions import db
from ..forms import LoginForm, RegisterForm
from ..models import NotificationPreference, User, UserPreference
from ..utils import safe_next_url
from .throttle import AttemptLimiter


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


def _limiter() -> AttemptLimiter:
    return current_app.extensions.setdefault("auth_attempt_limiter", AttemptLimiter())


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    form = LoginForm()
    if form.validate_on_submit():
        username_key = (form.username.data or "").strip().lower()
        limit = current_app.config["LOGIN_ATTEMPT_LIMIT"]
        window = current_app.config["LOGIN_ATTEMPT_WINDOW_SECONDS"]
        user_key = f"login-user:{username_key}"
        ip_key = f"login-ip:{request.remote_addr}"
        limiter = _limiter()
        if limiter.is_blocked(user_key, limit, window) or limiter.is_blocked(ip_key, limit * 3, window):
            flash("Too many sign-in attempts. Please wait a few minutes and try again.", "error")
            return render_template("auth/login.html", form=form), 429
        user = db.session.scalar(select(User).where(User.username_key == username_key))
        if user and user.check_password(form.password.data):
            limiter.reset(user_key)
            login_user(user, remember=form.remember.data)
            flash(f"Welcome back, {user.display_name.split()[0]}!", "success")
            return redirect(safe_next_url(request.args.get("next")))
        limiter.record(user_key, window)
        limiter.record(ip_key, window)
        flash("Invalid username or password.", "error")
    return render_template("auth/login.html", form=form)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    form = RegisterForm()
    if form.validate_on_submit():
        ip_key = f"register-ip:{request.remote_addr}"
        window = current_app.config["REGISTER_ATTEMPT_WINDOW_SECONDS"]
        if _limiter().is_blocked(ip_key, current_app.config["REGISTER_ATTEMPT_LIMIT"], window):
            flash("Too many new accounts from this network. Please try again later.", "error")
            return render_template("auth/register.html", form=form), 429
        _limiter().record(ip_key, window)
        username = form.username.data.strip()
        display_name = (form.display_name.data or "").strip() or username
        user = User(
            username=username,
            username_key=username.lower(),
            display_name=display_name,
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.flush()
        db.session.add(
            UserPreference(
                user_id=user.id,
                interests="",
                free_text="",
                commitment=3,
                meeting_style="Either",
                timezone="America/New_York",
                campus="BMCC",
            )
        )
        db.session.add(
            NotificationPreference(
                user_id=user.id,
                sms_opt_in=False,
                phone="",
                calendar_email_opt_in=False,
                email="",
                event_alerts=True,
                announcement_alerts=True,
            )
        )
        db.session.commit()
        login_user(user)
        flash("Your account is ready. Add your interests to personalize recommendations.", "success")
        return redirect(url_for("main.preferences"))
    return render_template("auth/register.html", form=form)


@auth_bp.post("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been signed out.", "info")
    return redirect(url_for("auth.login"))
