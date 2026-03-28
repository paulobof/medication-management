"""Use case: update an existing prescription."""

from app.application.dtos.prescription_dto import PrescriptionOutputDTO, UpdatePrescriptionDTO
from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.prescription_repository import PrescriptionRepository


class UpdatePrescription:
    """Updates an existing prescription."""

    def __init__(self, repository: PrescriptionRepository) -> None:
        self._repository = repository

    def execute(self, prescription_id: str, dto: UpdatePrescriptionDTO) -> PrescriptionOutputDTO:
        prescription = self._repository.get_by_id(prescription_id)
        if not prescription:
            raise EntityNotFoundError(f"Prescription {prescription_id} not found")

        prescription.dosage_value = dto.dosage_value
        prescription.dosage_unit = dto.dosage_unit
        prescription.schedule = dto.schedule
        prescription.time_slots = dto.time_slots
        prescription.instructions = dto.instructions
        prescription.storage_location_id = dto.storage_location_id
        prescription.active = dto.active
        saved = self._repository.save(prescription)
        return PrescriptionOutputDTO(
            id=saved.id,
            user_id=saved.user_id,
            medication_id=saved.medication_id,
            dosage_value=saved.dosage_value,
            dosage_unit=saved.dosage_unit,
            schedule=saved.schedule,
            time_slots=saved.time_slots,
            instructions=saved.instructions,
            storage_location_id=saved.storage_location_id,
            active=saved.active,
        )
