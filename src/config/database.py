import os

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_database(app) -> SQLAlchemy:
    """Initialize database with Flask app"""

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "sqlite:///database.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    return db
