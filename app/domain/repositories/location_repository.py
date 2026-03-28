"""Repository protocol for Location entity."""

from typing import Protocol

from app.domain.entities.location import Location


class LocationRepository(Protocol):
    """Abstract repository for Location persistence."""

    def get_by_id(self, location_id: str) -> Location | None: ...

    def list_all(self) -> list[Location]: ...

    def list_by_type(self, location_type: str) -> list[Location]: ...

    def list_active(self) -> list[Location]: ...

    def save(self, location: Location) -> Location: ...

    def delete(self, location_id: str) -> None: ...
