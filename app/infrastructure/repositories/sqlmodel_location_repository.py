"""SQLModel implementation of LocationRepository."""

from sqlmodel import Session, select

from app.domain.entities.location import Location
from app.infrastructure.database.models.location_model import LocationModel
from app.infrastructure.mappers import location_mapper


class SqlModelLocationRepository:
    """Concrete repository for Location persistence using SQLModel."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, location_id: str) -> Location | None:
        """Get a location by ID."""
        model = self._session.get(LocationModel, location_id)
        return location_mapper.to_entity(model) if model else None

    def list_all(self) -> list[Location]:
        """List all locations."""
        stmt = select(LocationModel)
        models = self._session.exec(stmt).all()
        return [location_mapper.to_entity(m) for m in models]

    def list_by_type(self, location_type: str) -> list[Location]:
        """List locations by type (storage or purchase)."""
        stmt = select(LocationModel).where(LocationModel.location_type == location_type)
        models = self._session.exec(stmt).all()
        return [location_mapper.to_entity(m) for m in models]

    def list_active(self) -> list[Location]:
        """List all active locations."""
        stmt = select(LocationModel).where(LocationModel.active == True)  # noqa: E712
        models = self._session.exec(stmt).all()
        return [location_mapper.to_entity(m) for m in models]

    def save(self, location: Location) -> Location:
        """Save (create or update) a location."""
        existing = self._session.get(LocationModel, location.id)
        if existing:
            existing.name = location.name
            existing.location_type = location.location_type
            existing.address = location.address
            existing.website = location.website
            existing.phone = location.phone
            existing.active = location.active
            self._session.add(existing)
        else:
            model = location_mapper.to_model(location)
            self._session.add(model)
        self._session.commit()
        return location

    def delete(self, location_id: str) -> None:
        """Delete a location by ID."""
        model = self._session.get(LocationModel, location_id)
        if model:
            self._session.delete(model)
            self._session.commit()
