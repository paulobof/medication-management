"""SQLModel table for Medication entity."""

from uuid import uuid4

from sqlmodel import Field, SQLModel


class MedicationModel(SQLModel, table=True):
    """Persistent representation of a Medication."""

    __tablename__ = "medications"

    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    name: str
    default_unit: str = "comprimido"
    description: str = ""
    purchase_location_id: str | None = Field(default=None, foreign_key="locations.id")
    delivery_lead_time_days: int = 0
