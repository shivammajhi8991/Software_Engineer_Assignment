from flask import Flask

from app.models import db
from app.routes.users import users_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    app.register_blueprint(users_bp)

    return app
