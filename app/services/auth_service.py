from flask_jwt_extended import create_access_token

from app.services.user_service import UserNotFoundError, ValidationError, get_user_by_email


def login_user(payload: dict | None) -> dict:
    if not isinstance(payload, dict):
        raise ValidationError("Invalid JSON payload")

    email = payload.get("email")
    if not isinstance(email, str) or not email.strip():
        raise ValidationError("email is required")

    user = get_user_by_email(email)
    token = create_access_token(
        identity=str(user.id),
        additional_claims={"email": user.email, "role": user.role},
    )

    return {
        "access_token": token,
        "user": user.to_dict(),
    }
