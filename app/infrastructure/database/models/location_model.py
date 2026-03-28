"""SQLModel table for Location entity."""

from uuid import uuid4

from sqlmodel import Field, SQLModel


class LocationModel(SQLModel, table=True):
    """Persistent representation of a Location."""

    __tablename__ = "locations"

    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    name: str
    location_type: str = "storage"
    address: str = ""
    website: str = ""
    phone: str = ""
    active: bool = True
