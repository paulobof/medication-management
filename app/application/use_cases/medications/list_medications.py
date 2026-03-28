"""Use case: list medications."""

from app.application.dtos.medication_dto import MedicationOutputDTO
from app.domain.repositories.medication_repository import MedicationRepository


class ListMedications:
    """Lists all medications in the catalog."""

    def __init__(self, repository: MedicationRepository) -> None:
        self._repository = repository

    def execute(self) -> list[MedicationOutputDTO]:
        medications = self._repository.list_all()
        return [
            MedicationOutputDTO(
                id=m.id,
                name=m.name,
                default_unit=m.default_unit,
                description=m.description,
                purchase_location_id=m.purchase_location_id,
                delivery_lead_time_days=m.delivery_lead_time_days,
            )
            for m in medications
        ]
