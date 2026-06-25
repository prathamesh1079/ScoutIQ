from flask import Flask

from config import Config

from app.database.db import db

from app.routes.health_routes import health_bp


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(
        health_bp,
        url_prefix="/api"
    )

    return app