"""SQLModel implementation of PrescriptionRepository."""

from sqlmodel import Session, select

from app.domain.entities.prescription import Prescription
from app.infrastructure.database.models.prescription_model import PrescriptionModel
from app.infrastructure.mappers import prescription_mapper


class SqlModelPrescriptionRepository:
    """Concrete repository for Prescription persistence using SQLModel."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, prescription_id: str) -> Prescription | None:
        """Get a prescription by ID."""
        model = self._session.get(PrescriptionModel, prescription_id)
        return prescription_mapper.to_entity(model) if model else None

    def list_all(self) -> list[Prescription]:
        """List all prescriptions."""
        stmt = select(PrescriptionModel)
        models = self._session.exec(stmt).all()
        return [prescription_mapper.to_entity(m) for m in models]

    def list_active(self) -> list[Prescription]:
        """List all active prescriptions."""
        stmt = select(PrescriptionModel).where(
            PrescriptionModel.active == True  # noqa: E712
        )
        models = self._session.exec(stmt).all()
        return [prescription_mapper.to_entity(m) for m in models]

    def list_by_user(self, user_id: str) -> list[Prescription]:
        """List all prescriptions for a user."""
        stmt = select(PrescriptionModel).where(PrescriptionModel.user_id == user_id)
        models = self._session.exec(stmt).all()
        return [prescription_mapper.to_entity(m) for m in models]

    def list_by_medication(self, medication_id: str) -> list[Prescription]:
        """List all prescriptions for a medication."""
        stmt = select(PrescriptionModel).where(PrescriptionModel.medication_id == medication_id)
        models = self._session.exec(stmt).all()
        return [prescription_mapper.to_entity(m) for m in models]

    def list_active_by_medication(self, medication_id: str) -> list[Prescription]:
        """List all active prescriptions for a medication."""
        stmt = select(PrescriptionModel).where(
            PrescriptionModel.medication_id == medication_id,
            PrescriptionModel.active == True,  # noqa: E712
        )
        models = self._session.exec(stmt).all()
        return [prescription_mapper.to_entity(m) for m in models]

    def save(self, prescription: Prescription) -> Prescription:
        """Save (create or update) a prescription."""
        import json

        existing = self._session.get(PrescriptionModel, prescription.id)
        if existing:
            existing.user_id = prescription.user_id
            existing.medication_id = prescription.medication_id
            existing.dosage_value = prescription.dosage_value
            existing.dosage_unit = prescription.dosage_unit
            existing.schedule_json = json.dumps(prescription.schedule)
            existing.time_slots = prescription.time_slots
            existing.instructions = prescription.instructions
            existing.storage_location_id = prescription.storage_location_id
            existing.active = prescription.active
            self._session.add(existing)
        else:
            model = prescription_mapper.to_model(prescription)
            self._session.add(model)
        self._session.commit()
        return prescription

    def delete(self, prescription_id: str) -> None:
        """Delete a prescription by ID."""
        model = self._session.get(PrescriptionModel, prescription_id)
        if model:
            self._session.delete(model)
            self._session.commit()
