"""DTOs for Location operations."""

from pydantic import BaseModel, Field


class CreateLocationDTO(BaseModel):
    """Input data for creating a location."""

    name: str = Field(min_length=1)
    location_type: str = "storage"
    address: str = ""
    website: str = ""
    phone: str = ""


class UpdateLocationDTO(BaseModel):
    """Input data for updating a location."""

    name: str = Field(min_length=1)
    location_type: str = "storage"
    address: str = ""
    website: str = ""
    phone: str = ""
    active: bool = True


class LocationOutputDTO(BaseModel):
    """Output data for a location."""

    id: str
    name: str
    location_type: str
    address: str
    website: str
    phone: str
    active: bool
