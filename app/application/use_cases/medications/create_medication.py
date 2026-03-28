"""Use case: create a new medication."""

from app.application.dtos.medication_dto import CreateMedicationDTO, MedicationOutputDTO
from app.domain.entities.medication import Medication
from app.domain.repositories.medication_repository import MedicationRepository


class CreateMedication:
    """Creates a new medication in the catalog."""

    def __init__(self, repository: MedicationRepository) -> None:
        self._repository = repository

    def execute(self, dto: CreateMedicationDTO) -> MedicationOutputDTO:
        medication = Medication(
            name=dto.name,
            default_unit=dto.default_unit,
            description=dto.description,
            purchase_location_id=dto.purchase_location_id,
            delivery_lead_time_days=dto.delivery_lead_time_days,
        )
        saved = self._repository.save(medication)
        return MedicationOutputDTO(
            id=saved.id,
            name=saved.name,
            default_unit=saved.default_unit,
            description=saved.description,
            purchase_location_id=saved.purchase_location_id,
            delivery_lead_time_days=saved.delivery_lead_time_days,
        )
