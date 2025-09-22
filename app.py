import os

from flask import Flask

from src.config.containers import build_containers
from src.config.database import init_database


def create_app() -> Flask:
    """Entry point of the application."""

    app = Flask(__name__)

    # Initialize DB
    init_database(app)

    # Build containers and register blueprints
    containers = build_containers()
    product_controller = containers["controllers"]["product_controller"]
    app.register_blueprint(product_controller.blueprint)
    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
