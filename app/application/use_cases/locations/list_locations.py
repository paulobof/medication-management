"""Use case: list locations."""

from app.application.dtos.location_dto import LocationOutputDTO
from app.domain.repositories.location_repository import LocationRepository


class ListLocations:
    """Lists all active locations."""

    def __init__(self, repository: LocationRepository) -> None:
        self._repository = repository

    def execute(self, location_type: str | None = None) -> list[LocationOutputDTO]:
        if location_type:
            locations = self._repository.list_by_type(location_type)
        else:
            locations = self._repository.list_active()
        return [
            LocationOutputDTO(
                id=loc.id,
                name=loc.name,
                location_type=loc.location_type,
                address=loc.address,
                website=loc.website,
                phone=loc.phone,
                active=loc.active,
            )
            for loc in locations
        ]
