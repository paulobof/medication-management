"""Use case: update an existing user."""

from app.application.dtos.user_dto import UpdateUserDTO, UserOutputDTO
from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.user_repository import UserRepository


class UpdateUser:
    """Updates an existing user's data."""

    def __init__(self, repository: UserRepository) -> None:
        self._repository = repository

    def execute(self, user_id: str, dto: UpdateUserDTO) -> UserOutputDTO:
        user = self._repository.get_by_id(user_id)
        if not user:
            raise EntityNotFoundError(f"User {user_id} not found")

        user.name = dto.name
        user.nickname = dto.nickname
        user.phone = dto.phone
        user.active = dto.active
        saved = self._repository.save(user)
        return UserOutputDTO(
            id=saved.id,
            name=saved.name,
            nickname=saved.nickname,
            phone=saved.phone,
            active=saved.active,
        )
