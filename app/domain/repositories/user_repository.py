"""Repository protocol for User entity."""

from typing import Protocol

from app.domain.entities.user import User


class UserRepository(Protocol):
    """Abstract repository for User persistence."""

    def get_by_id(self, user_id: str) -> User | None: ...

    def list_active(self) -> list[User]: ...

    def list_all(self) -> list[User]: ...

    def save(self, user: User) -> User: ...

    def delete(self, user_id: str) -> None: ...
