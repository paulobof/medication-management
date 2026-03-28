"""Use case: list users."""

from app.application.dtos.user_dto import UserOutputDTO
from app.domain.repositories.user_repository import UserRepository


class ListUsers:
    """Lists all active users."""

    def __init__(self, repository: UserRepository) -> None:
        self._repository = repository

    def execute(self) -> list[UserOutputDTO]:
        users = self._repository.list_active()
        return [
            UserOutputDTO(
                id=u.id,
                name=u.name,
                nickname=u.nickname,
                phone=u.phone,
                active=u.active,
            )
            for u in users
        ]
