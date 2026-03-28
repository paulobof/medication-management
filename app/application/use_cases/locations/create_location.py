"""Use case: create a new location."""

from app.application.dtos.location_dto import CreateLocationDTO, LocationOutputDTO
from app.domain.entities.location import Location
from app.domain.repositories.location_repository import LocationRepository


class CreateLocation:
    """Creates a new storage or purchase location."""

    def __init__(self, repository: LocationRepository) -> None:
        self._repository = repository

    def execute(self, dto: CreateLocationDTO) -> LocationOutputDTO:
        location = Location(
            name=dto.name,
            location_type=dto.location_type,
            address=dto.address,
            website=dto.website,
            phone=dto.phone,
        )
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
