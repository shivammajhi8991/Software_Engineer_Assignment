from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt, jwt_required

from app.services.user_service import (
    DuplicateEmailError,
    UserNotFoundError,
    ValidationError,
    create_user,
    get_user,
    list_users,
)

users_bp = Blueprint("users", __name__)


@users_bp.get("/users")
@jwt_required()
def get_users():
    search = request.args.get("search")
    page = _parse_positive_int(request.args.get("page", 1), "page")
    limit = _parse_positive_int(request.args.get("limit", 10), "limit")

    response = list_users(search=search, page=page, limit=limit)
    return jsonify({"success": True, **response}), 200


@users_bp.post("/users")
@jwt_required()
def post_user():
    claims = get_jwt()
    if claims.get("role") != "admin":
        return jsonify({"success": False, "error": "Admin access required"}), 403

    try:
        user = create_user(request.get_json(silent=True))
    except ValidationError as exc:
        return jsonify({"success": False, "error": str(exc)}), 400
    except DuplicateEmailError as exc:
        return jsonify({"success": False, "error": str(exc)}), 409

    return jsonify({"success": True, "data": user.to_dict()}), 201


@users_bp.get("/users/<int:user_id>")
@jwt_required()
def get_user_by_id(user_id: int):
    try:
        user = get_user(user_id)
    except UserNotFoundError as exc:
        return jsonify({"success": False, "error": str(exc)}), 404

    return jsonify({"success": True, "data": user.to_dict()}), 200


@users_bp.errorhandler(ValueError)
def handle_value_error(exc: ValueError):
    return jsonify({"success": False, "error": str(exc)}), 400


def _parse_positive_int(value: str | int, field_name: str) -> int:
    try:
        parsed_value = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be an integer") from exc

    if parsed_value < 1:
        raise ValueError(f"{field_name} must be greater than 0")

    return parsed_value
