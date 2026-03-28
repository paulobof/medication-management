"""Mapper between PrescriptionModel and Prescription domain entity."""

import json

from app.domain.entities.prescription import Prescription
from app.infrastructure.database.models.prescription_model import PrescriptionModel


def to_entity(model: PrescriptionModel) -> Prescription:
    """Convert a PrescriptionModel to a Prescription domain entity."""
    return Prescription(
        id=model.id,
        user_id=model.user_id,
        medication_id=model.medication_id,
        dosage_value=model.dosage_value,
        dosage_unit=model.dosage_unit,
        schedule=json.loads(model.schedule_json),
        time_slots=model.time_slots,
        instructions=model.instructions,
        storage_location_id=model.storage_location_id,
        active=model.active,
    )


def to_model(entity: Prescription) -> PrescriptionModel:
    """Convert a Prescription domain entity to a PrescriptionModel."""
    return PrescriptionModel(
        id=entity.id,
        user_id=entity.user_id,
        medication_id=entity.medication_id,
        dosage_value=entity.dosage_value,
        dosage_unit=entity.dosage_unit,
        schedule_json=json.dumps(entity.schedule),
        time_slots=entity.time_slots,
        instructions=entity.instructions,
        storage_location_id=entity.storage_location_id,
        active=entity.active,
    )
