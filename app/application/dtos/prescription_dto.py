"""DTOs for Prescription operations."""

from typing import Any

from pydantic import BaseModel, Field


class CreatePrescriptionDTO(BaseModel):
    """Input data for creating a prescription."""

    user_id: str
    medication_id: str
    dosage_value: float = Field(gt=0)
    dosage_unit: str = "comprimido"
    schedule: dict[str, Any] = Field(default_factory=lambda: {"type": "daily"})
    time_slots: str = ""
    instructions: str = ""
    storage_location_id: str | None = None


class UpdatePrescriptionDTO(BaseModel):
    """Input data for updating a prescription."""

    dosage_value: float = Field(gt=0)
    dosage_unit: str = "comprimido"
    schedule: dict[str, Any] = Field(default_factory=lambda: {"type": "daily"})
    time_slots: str = ""
    instructions: str = ""
    storage_location_id: str | None = None
    active: bool = True


class PrescriptionOutputDTO(BaseModel):
    """Output data for a prescription."""

    id: str
    user_id: str
    medication_id: str
    dosage_value: float
    dosage_unit: str
    schedule: dict[str, Any]
    time_slots: str
    instructions: str
    storage_location_id: str | None
    active: bool
