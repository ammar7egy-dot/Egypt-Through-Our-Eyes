
from pathlib import Path

from flask import Flask


BASE_DIR = Path(__file__).resolve().parent.parent


def create_app():
    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "templates"),
        static_folder=str(BASE_DIR / "static")
    )

    app.config["SECRET_KEY"] = "development-secret-key"

    from app.routes import register_routes
    register_routes(app)

    return app
