from flask import Flask

def create_app():
    app = Flask(__name__)
    app.secret_key = "cuny-clubhub-dev-secret"

    from .routes.main import main
    from .routes.clubs import clubs
    from .routes.events import events
    from .routes.auth import auth

    app.register_blueprint(main)
    app.register_blueprint(clubs, url_prefix="/clubs")
    app.register_blueprint(events, url_prefix="/events")
    app.register_blueprint(auth, url_prefix="/auth")

    return app
