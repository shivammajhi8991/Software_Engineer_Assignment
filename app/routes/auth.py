from flask import Blueprint, jsonify, request

from app.services.auth_service import login_user
from app.services.user_service import UserNotFoundError, ValidationError

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/auth/login")
def post_login():
    try:
        payload = login_user(request.get_json(silent=True))
    except ValidationError as exc:
        return jsonify({"success": False, "error": str(exc)}), 400
    except UserNotFoundError as exc:
        return jsonify({"success": False, "error": str(exc)}), 404

    return jsonify({"success": True, "data": payload}), 200
