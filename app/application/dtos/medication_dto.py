"""DTOs for Medication operations."""

from pydantic import BaseModel, Field


class CreateMedicationDTO(BaseModel):
    """Input data for creating a medication."""

    name: str = Field(min_length=1)
    default_unit: str = "comprimido"
    description: str = ""
    purchase_location_id: str | None = None
    delivery_lead_time_days: int = Field(default=0, ge=0)


class UpdateMedicationDTO(BaseModel):
    """Input data for updating a medication."""

    name: str = Field(min_length=1)
    default_unit: str = "comprimido"
    description: str = ""
    purchase_location_id: str | None = None
    delivery_lead_time_days: int = Field(default=0, ge=0)


class MedicationOutputDTO(BaseModel):
    """Output data for a medication."""

    id: str
    name: str
    default_unit: str
    description: str
    purchase_location_id: str | None
    delivery_lead_time_days: int
