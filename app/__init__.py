from __future__ import annotations

import logging
import shutil
from datetime import datetime
from pathlib import Path

import click
from flask import Flask, flash, jsonify, redirect, render_template, request, url_for
from flask_login import current_user
from sqlalchemy import func, select, text
from werkzeug.middleware.proxy_fix import ProxyFix

from .config import DEVELOPMENT_SECRET_KEY, Config
from .cuny import ALL_CAMPUS, campus_label, campus_options
from .extensions import csrf, db, login_manager, migrate
from .models import Club, Notification
from .schema import ensure_campus_column
from .utils import day_label, format_date, format_datetime, format_time, is_htmx, pluralize, relative_time


logger = logging.getLogger("clubhub")


def create_app(config_object: type[Config] | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_object or Config)
    if not logger.handlers:
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    if app.config.get("APP_ENV") == "production" and app.config.get("SECRET_KEY") in (None, "", DEVELOPMENT_SECRET_KEY):
        raise RuntimeError("SECRET_KEY must be set to a unique random value when APP_ENV=production.")
    if app.config.get("TRUST_PROXY"):
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please sign in to continue."
    login_manager.login_message_category = "info"

    from .auth.routes import auth_bp
    from .clubs.routes import clubs_bp
    from .events.routes import events_bp
    from .main_routes import main_bp
    from .notifications.routes import notifications_bp
    from .officer_routes import officer_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(clubs_bp)
    app.register_blueprint(events_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(officer_bp)

    @app.template_filter("time")
    def _time_filter(value):
        return format_time(value)

    @app.template_filter("date")
    def _date_filter(value):
        return format_date(value)

    @app.template_filter("datetime")
    def _datetime_filter(value):
        return format_datetime(value)

    @app.template_filter("relative")
    def _relative_filter(value):
        return relative_time(value)

    @app.template_filter("day")
    def _day_filter(value):
        return day_label(value)

    @app.template_filter("pluralize")
    def _pluralize_filter(value, singular, plural=None):
        return pluralize(int(value or 0), singular, plural)

    from .events.calendar import google_calendar_url

    app.jinja_env.filters["google_calendar"] = google_calendar_url

    @app.context_processor
    def inject_app_context():
        context = {
            "unread_notification_count": 0,
            "my_clubs_count": 0,
            "officer_club_count": 0,
            "nav_clubs": [],
            "current_year": datetime.now().year,
            "selected_campus": "BMCC",
            "selected_campus_label": "BMCC",
            "selected_campus_full_name": "Borough of Manhattan Community College",
            "campus_options": campus_options(),
            "all_campus_code": ALL_CAMPUS,
        }
        if current_user.is_authenticated:
            unread = db.session.scalar(
                select(func.count(Notification.id)).where(
                    Notification.user_id == current_user.id,
                    Notification.read_at.is_(None),
                )
            )
            clubs = db.session.scalars(
                select(Club).where(Club.id.in_(current_user.member_club_ids or [-1])).order_by(Club.name)
            ).all()
            context.update(
                {
                    "unread_notification_count": unread or 0,
                    "my_clubs_count": len(current_user.member_club_ids),
                    "officer_club_count": len(current_user.officer_club_ids),
                    "nav_clubs": clubs,
                    "current_year": datetime.now().year,
                    "selected_campus": (current_user.preferences.campus or "BMCC") if current_user.preferences else "BMCC",
                    "selected_campus_label": campus_label(
                        (current_user.preferences.campus or "BMCC") if current_user.preferences else "BMCC"
                    ),
                    "selected_campus_full_name": (
                        current_user.preferences.campus_full_name
                        if current_user.preferences
                        else "Borough of Manhattan Community College"
                    ),
                }
            )
        return context

    @login_manager.unauthorized_handler
    def unauthorized():
        if is_htmx():
            return "", 401, {"HX-Redirect": url_for("auth.login", next=request.path)}
        flash("Please sign in to continue.", "info")
        return redirect(url_for("auth.login", next=request.path))

    @app.errorhandler(403)
    def forbidden(error):
        if is_htmx():
            return "", 403, {
                "HX-Trigger": '{"toast": {"type": "error", "message": "Only club officers can do that."}}'
            }
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(error):
        db.session.rollback()
        return render_template("errors/500.html"), 500

    @app.after_request
    def security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        if app.config.get("SESSION_COOKIE_SECURE"):
            response.headers.setdefault("Strict-Transport-Security", "max-age=31536000")
        return response

    @app.get("/healthz")
    def health_check():
        try:
            db.session.execute(text("SELECT 1"))
            database = "ok"
        except Exception:
            logger.exception("Health check database query failed")
            database = "error"
        payload = {
            "status": "ok" if database == "ok" else "error",
            "database": database,
            "ocr": _tesseract_path(app) is not None,
            "scheme": request.scheme,
        }
        return jsonify(payload), 200 if database == "ok" else 503

    @app.errorhandler(413)
    def file_too_large(error):
        flash("That file is too large. Uploads are limited to 10 MB.", "error")
        return redirect(url_for("officer.flyers"))

    @app.errorhandler(400)
    def bad_request(error):
        if is_htmx():
            return "", 400, {
                "HX-Trigger": '{"toast": {"type": "error", "message": "The form expired. Please try again."}}'
            }
        return render_template("errors/400.html"), 400

    @app.cli.command("init-db")
    def init_db_command():
        db.create_all()
        click.echo("Database tables created.")

    @app.cli.command("seed-demo")
    @click.option("--force", is_flag=True, help="Reset existing data.")
    def seed_demo_command(force: bool):
        from .seed import seed_demo

        db.create_all()
        created = seed_demo(force=force)
        click.echo("Demo data seeded." if created else "Database already contains data. Use --force to reset.")

    @app.cli.command("reset-db")
    def reset_db_command():
        from .seed import seed_demo

        db.drop_all()
        db.create_all()
        seed_demo(force=True)
        click.echo("Database reset and demo data seeded.")

    with app.app_context():
        db.create_all()
        ensure_campus_column()
        seeded = False
        if app.config.get("AUTO_SEED"):
            from .seed import seed_demo

            seeded = seed_demo()

        if not app.config.get("TESTING"):
            logger.info(
                "ClubHub started: env=%s database=%s uploads=%s ocr=%s sms=%s demo_seeded_now=%s",
                app.config.get("APP_ENV"),
                db.engine.url.render_as_string(hide_password=True),
                app.config["UPLOAD_FOLDER"],
                _tesseract_path(app) or "unavailable",
                app.config.get("SMS_PROVIDER"),
                seeded,
            )
    return app


def _tesseract_path(app: Flask) -> str | None:
    configured = app.config.get("TESSERACT_CMD")
    if configured and Path(configured).exists():
        return configured
    return shutil.which("tesseract")
