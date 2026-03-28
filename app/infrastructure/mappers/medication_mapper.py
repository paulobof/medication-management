"""Mapper between MedicationModel and Medication domain entity."""

from app.domain.entities.medication import Medication
from app.infrastructure.database.models.medication_model import MedicationModel


def to_entity(model: MedicationModel) -> Medication:
    """Convert a MedicationModel to a Medication domain entity."""
    return Medication(
        id=model.id,
        name=model.name,
        default_unit=model.default_unit,
        description=model.description,
        purchase_location_id=model.purchase_location_id,
        delivery_lead_time_days=model.delivery_lead_time_days,
    )


def to_model(entity: Medication) -> MedicationModel:
    """Convert a Medication domain entity to a MedicationModel."""
    return MedicationModel(
        id=entity.id,
        name=entity.name,
        default_unit=entity.default_unit,
        description=entity.description,
        purchase_location_id=entity.purchase_location_id,
        delivery_lead_time_days=entity.delivery_lead_time_days,
    )
