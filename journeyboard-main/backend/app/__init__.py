from flask import Flask
from flask_cors import CORS

from app.config import Config
from app.extensions import db, migrate
from app.routes.health import health_bp
"""
Author: Lam Phung
Function: Initialize the Flask application with config, db (import models), routes
"""


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)

    db.init_app(app)
    migrate.init_app(app, db)

    # Load all SQLAlchemy models - detection from Flask Migrate
    from app import models

    from app.routes.health import health_bp
    from app.routes.pages import pages_bp

    app.register_blueprint(pages_bp)
    app.register_blueprint(health_bp, url_prefix="/api")

    return app
