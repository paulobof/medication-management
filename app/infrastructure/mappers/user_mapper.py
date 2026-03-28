"""Mapper between UserModel and User domain entity."""

from app.domain.entities.user import User
from app.infrastructure.database.models.user_model import UserModel


def to_entity(model: UserModel) -> User:
    """Convert a UserModel to a User domain entity."""
    return User(
        id=model.id,
        name=model.name,
        nickname=model.nickname,
        phone=model.phone,
        active=model.active,
    )


def to_model(entity: User) -> UserModel:
    """Convert a User domain entity to a UserModel."""
    return UserModel(
        id=entity.id,
        name=entity.name,
        nickname=entity.nickname,
        phone=entity.phone,
        active=entity.active,
    )
