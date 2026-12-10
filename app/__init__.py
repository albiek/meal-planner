"""Application factory."""
from pathlib import Path

from flask import Flask
from flask_wtf import CSRFProtect
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import Config

# Shared SQLAlchemy pieces. Models are imported in app/models.py.
Base = declarative_base()
_engine = None
_SessionLocal = None


def init_db(app):
    global _engine, _SessionLocal
    app.config.setdefault("SQLALCHEMY_DATABASE_URI", app.config.get("DATABASE_URL"))
    Path(app.config["DATA_DIR"]).mkdir(parents=True, exist_ok=True)
    _engine = create_engine(app.config["DATABASE_URL"], echo=False, future=True)
    _SessionLocal = sessionmaker(bind=_engine, autoflush=False, autocommit=False, future=True)

    from app import models  # noqa: F401  (ensure models are registered)

    Base.metadata.create_all(_engine)


def get_session():
    return _SessionLocal()


def create_app(config_object=None):
    app = Flask(__name__)
    app.config.from_object(config_object or Config)

    csrf = CSRFProtect(app)

    init_db(app)

    @app.context_processor
    def inject_globals():
        from flask import session
        from datetime import datetime

        return {
            "now": datetime.now(),
            "current_year": datetime.now().year,
            "logged_in": bool(session.get("logged_in")),
        }

    from app.auth import auth_bp
    from app.views import views_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(views_bp)

    @app.errorhandler(404)
    def not_found(e):
        return app.response_class(
            _render(app, "error.html", {"title": "Not found", "code": 404, "message": "That page does not exist."}),
            status=404,
            content_type="text/html",
        )

    return app


def _render(app, template, context):
    from flask import render_template

    return render_template(template, **context)
