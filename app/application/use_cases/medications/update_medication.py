"""Use case: update an existing medication."""

from app.application.dtos.medication_dto import MedicationOutputDTO, UpdateMedicationDTO
from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.medication_repository import MedicationRepository


class UpdateMedication:
    """Updates an existing medication's data."""

    def __init__(self, repository: MedicationRepository) -> None:
        self._repository = repository

    def execute(self, medication_id: str, dto: UpdateMedicationDTO) -> MedicationOutputDTO:
        medication = self._repository.get_by_id(medication_id)
        if not medication:
            raise EntityNotFoundError(f"Medication {medication_id} not found")

        medication.name = dto.name
        medication.default_unit = dto.default_unit
        medication.description = dto.description
        medication.purchase_location_id = dto.purchase_location_id
        medication.delivery_lead_time_days = dto.delivery_lead_time_days
        saved = self._repository.save(medication)
        return MedicationOutputDTO(
            id=saved.id,
            name=saved.name,
            default_unit=saved.default_unit,
            description=saved.description,
            purchase_location_id=saved.purchase_location_id,
            delivery_lead_time_days=saved.delivery_lead_time_days,
        )
