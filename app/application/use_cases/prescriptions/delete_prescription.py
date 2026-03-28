"""Use case: delete a prescription."""

from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.prescription_repository import PrescriptionRepository


class DeletePrescription:
    """Deactivates a prescription."""

    def __init__(self, repository: PrescriptionRepository) -> None:
        self._repository = repository

    def execute(self, prescription_id: str) -> None:
        prescription = self._repository.get_by_id(prescription_id)
        if not prescription:
            raise EntityNotFoundError(f"Prescription {prescription_id} not found")
        prescription.active = False
        self._repository.save(prescription)
