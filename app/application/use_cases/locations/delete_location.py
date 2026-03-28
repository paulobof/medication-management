"""Use case: delete a location."""

from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.location_repository import LocationRepository


class DeleteLocation:
    """Soft-deletes a location (sets active=False)."""

    def __init__(self, repository: LocationRepository) -> None:
        self._repository = repository

    def execute(self, location_id: str) -> None:
        location = self._repository.get_by_id(location_id)
        if not location:
            raise EntityNotFoundError(f"Location {location_id} not found")
        location.active = False
        self._repository.save(location)
