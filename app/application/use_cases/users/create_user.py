"""Use case: create a new user."""

from app.application.dtos.user_dto import CreateUserDTO, UserOutputDTO
from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository


class CreateUser:
    """Creates a new household user."""

    def __init__(self, repository: UserRepository) -> None:
        self._repository = repository

    def execute(self, dto: CreateUserDTO) -> UserOutputDTO:
        user = User(name=dto.name, nickname=dto.nickname, phone=dto.phone)
        saved = self._repository.save(user)
        return UserOutputDTO(
            id=saved.id,
            name=saved.name,
            nickname=saved.nickname,
            phone=saved.phone,
            active=saved.active,
        )
