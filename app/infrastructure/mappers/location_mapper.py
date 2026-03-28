"""Mapper between LocationModel and Location domain entity."""

from app.domain.entities.location import Location
from app.infrastructure.database.models.location_model import LocationModel


def to_entity(model: LocationModel) -> Location:
    """Convert a LocationModel to a Location domain entity."""
    return Location(
        id=model.id,
        name=model.name,
        location_type=model.location_type,
        address=model.address,
        website=model.website,
        phone=model.phone,
        active=model.active,
    )


def to_model(entity: Location) -> LocationModel:
    """Convert a Location domain entity to a LocationModel."""
    return LocationModel(
        id=entity.id,
        name=entity.name,
        location_type=entity.location_type,
        address=entity.address,
        website=entity.website,
        phone=entity.phone,
        active=entity.active,
    )
