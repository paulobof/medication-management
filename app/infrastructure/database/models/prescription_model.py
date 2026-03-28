"""SQLModel table for Prescription entity."""

import json
from typing import Any
from uuid import uuid4

from sqlmodel import Column, Field, SQLModel, Text


class PrescriptionModel(SQLModel, table=True):
    """Persistent representation of a Prescription."""

    __tablename__ = "prescriptions"

    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="users.id")
    medication_id: str = Field(foreign_key="medications.id")
    dosage_value: float
    dosage_unit: str
    schedule_json: str = Field(default='{"type": "daily"}', sa_column=Column(Text))
    time_slots: str = ""
    instructions: str = ""
    storage_location_id: str | None = Field(default=None, foreign_key="locations.id")
    active: bool = True

    @property
    def schedule(self) -> dict[str, Any]:
        """Deserialize the schedule JSON."""
        return json.loads(self.schedule_json)

    @schedule.setter
    def schedule(self, value: dict[str, Any]) -> None:
        """Serialize the schedule to JSON."""
        self.schedule_json = json.dumps(value)
