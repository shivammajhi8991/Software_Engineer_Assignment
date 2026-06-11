from flask import Flask
from flask_jwt_extended import JWTManager

from app.models import db
from app.routes.auth import auth_bp
from app.routes.users import users_bp

jwt = JWTManager()


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    jwt.init_app(app)
    app.register_blueprint(auth_bp)
    app.register_blueprint(users_bp)

    return app
