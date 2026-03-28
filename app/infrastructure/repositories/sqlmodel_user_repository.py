"""SQLModel implementation of UserRepository."""

from sqlmodel import Session, select

from app.domain.entities.user import User
from app.infrastructure.database.models.user_model import UserModel
from app.infrastructure.mappers import user_mapper


class SqlModelUserRepository:
    """Concrete repository for User persistence using SQLModel."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, user_id: str) -> User | None:
        """Get a user by ID."""
        model = self._session.get(UserModel, user_id)
        return user_mapper.to_entity(model) if model else None

    def list_active(self) -> list[User]:
        """List all active users."""
        stmt = select(UserModel).where(UserModel.active == True)  # noqa: E712
        models = self._session.exec(stmt).all()
        return [user_mapper.to_entity(m) for m in models]

    def list_all(self) -> list[User]:
        """List all users."""
        stmt = select(UserModel)
        models = self._session.exec(stmt).all()
        return [user_mapper.to_entity(m) for m in models]

    def save(self, user: User) -> User:
        """Save (create or update) a user."""
        existing = self._session.get(UserModel, user.id)
        if existing:
            existing.name = user.name
            existing.nickname = user.nickname
            existing.phone = user.phone
            existing.active = user.active
            self._session.add(existing)
        else:
            model = user_mapper.to_model(user)
            self._session.add(model)
        self._session.commit()
        return user

    def delete(self, user_id: str) -> None:
        """Delete a user by ID."""
        model = self._session.get(UserModel, user_id)
        if model:
            self._session.delete(model)
            self._session.commit()
