import re

from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError

from app.models import db
from app.models.user import User

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class UserNotFoundError(Exception):
    pass


class DuplicateEmailError(Exception):
    pass


class ValidationError(Exception):
    pass


def list_users(search: str | None, page: int, limit: int) -> dict:
    query = User.query

    if search:
        search_term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                User.name.ilike(search_term),
                User.email.ilike(search_term),
            )
        )

    pagination = query.order_by(User.id.asc()).paginate(
        page=page,
        per_page=limit,
        error_out=False,
    )

    return {
        "items": [user.to_dict() for user in pagination.items],
        "page": pagination.page,
        "limit": pagination.per_page,
        "total": pagination.total,
    }


def get_user(user_id: int) -> User:
    user = db.session.get(User, user_id)
    if user is None:
        raise UserNotFoundError("User not found")
    return user


def get_user_by_email(email: str) -> User:
    user = User.query.filter_by(email=email.strip()).first()
    if user is None:
        raise UserNotFoundError("User not found")
    return user


def create_user(payload: dict) -> User:
    cleaned_payload = _validate_payload(payload)
    user = User(**cleaned_payload)
    db.session.add(user)

    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise DuplicateEmailError("Email already exists") from exc

    return user


def _validate_payload(payload: dict | None) -> dict:
    if not isinstance(payload, dict):
        raise ValidationError("Invalid JSON payload")

    required_fields = ("name", "email", "role")
    cleaned_payload = {}

    for field in required_fields:
        value = payload.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(f"{field} is required")
        cleaned_payload[field] = value.strip()

    if not EMAIL_PATTERN.match(cleaned_payload["email"]):
        raise ValidationError("Invalid email format")

    return cleaned_payload
