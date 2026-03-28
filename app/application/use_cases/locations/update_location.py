"""Use case: update an existing location."""

from app.application.dtos.location_dto import LocationOutputDTO, UpdateLocationDTO
from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.location_repository import LocationRepository


class UpdateLocation:
    """Updates an existing location's data."""

    def __init__(self, repository: LocationRepository) -> None:
        self._repository = repository

    def execute(self, location_id: str, dto: UpdateLocationDTO) -> LocationOutputDTO:
        location = self._repository.get_by_id(location_id)
        if not location:
            raise EntityNotFoundError(f"Location {location_id} not found")

        location.name = dto.name
        location.location_type = dto.location_type
        location.address = dto.address
        location.website = dto.website
        location.phone = dto.phone
        location.active = dto.active
        saved = self._repository.save(location)
        return LocationOutputDTO(
            id=saved.id,
            name=saved.name,
            location_type=saved.location_type,
            address=saved.address,
            website=saved.website,
            phone=saved.phone,
            active=saved.active,
        )
