"""SQLModel implementation of MedicationRepository."""

from sqlmodel import Session, select

from app.domain.entities.medication import Medication
from app.infrastructure.database.models.medication_model import MedicationModel
from app.infrastructure.mappers import medication_mapper


class SqlModelMedicationRepository:
    """Concrete repository for Medication persistence using SQLModel."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, medication_id: str) -> Medication | None:
        """Get a medication by ID."""
        model = self._session.get(MedicationModel, medication_id)
        return medication_mapper.to_entity(model) if model else None

    def list_all(self) -> list[Medication]:
        """List all medications."""
        stmt = select(MedicationModel)
        models = self._session.exec(stmt).all()
        return [medication_mapper.to_entity(m) for m in models]

    def save(self, medication: Medication) -> Medication:
        """Save (create or update) a medication."""
        existing = self._session.get(MedicationModel, medication.id)
        if existing:
            existing.name = medication.name
            existing.default_unit = medication.default_unit
            existing.description = medication.description
            existing.purchase_location_id = medication.purchase_location_id
            existing.delivery_lead_time_days = medication.delivery_lead_time_days
            self._session.add(existing)
        else:
            model = medication_mapper.to_model(medication)
            self._session.add(model)
        self._session.commit()
        return medication

    def delete(self, medication_id: str) -> None:
        """Delete a medication by ID."""
        model = self._session.get(MedicationModel, medication_id)
        if model:
            self._session.delete(model)
            self._session.commit()
