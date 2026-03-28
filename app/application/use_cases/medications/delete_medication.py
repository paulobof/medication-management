"""Use case: delete a medication."""

from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.medication_repository import MedicationRepository


class DeleteMedication:
    """Deletes a medication from the catalog."""

    def __init__(self, repository: MedicationRepository) -> None:
        self._repository = repository

    def execute(self, medication_id: str) -> None:
        medication = self._repository.get_by_id(medication_id)
        if not medication:
            raise EntityNotFoundError(f"Medication {medication_id} not found")
        self._repository.delete(medication_id)
