"""Use case: list prescriptions."""

from app.application.dtos.prescription_dto import PrescriptionOutputDTO
from app.domain.repositories.prescription_repository import PrescriptionRepository


class ListPrescriptions:
    """Lists prescriptions, optionally filtered by user."""

    def __init__(self, repository: PrescriptionRepository) -> None:
        self._repository = repository

    def execute(self, user_id: str | None = None) -> list[PrescriptionOutputDTO]:
        if user_id:
            prescriptions = self._repository.list_by_user(user_id)
        else:
            prescriptions = self._repository.list_active()
        return [
            PrescriptionOutputDTO(
                id=p.id,
                user_id=p.user_id,
                medication_id=p.medication_id,
                dosage_value=p.dosage_value,
                dosage_unit=p.dosage_unit,
                schedule=p.schedule,
                time_slots=p.time_slots,
                instructions=p.instructions,
                storage_location_id=p.storage_location_id,
                active=p.active,
            )
            for p in prescriptions
        ]
