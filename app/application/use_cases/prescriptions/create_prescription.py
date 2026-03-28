"""Use case: create a new prescription."""

from app.application.dtos.prescription_dto import CreatePrescriptionDTO, PrescriptionOutputDTO
from app.domain.entities.prescription import Prescription
from app.domain.exceptions import EntityNotFoundError
from app.domain.repositories.medication_repository import MedicationRepository
from app.domain.repositories.prescription_repository import PrescriptionRepository
from app.domain.repositories.user_repository import UserRepository


class CreatePrescription:
    """Creates a prescription linking a user to a medication with a schedule."""

    def __init__(
        self,
        repository: PrescriptionRepository,
        user_repository: UserRepository,
        medication_repository: MedicationRepository,
    ) -> None:
        self._repository = repository
        self._user_repo = user_repository
        self._med_repo = medication_repository

    def execute(self, dto: CreatePrescriptionDTO) -> PrescriptionOutputDTO:
        if not self._user_repo.get_by_id(dto.user_id):
            raise EntityNotFoundError(f"User {dto.user_id} not found")
        if not self._med_repo.get_by_id(dto.medication_id):
            raise EntityNotFoundError(f"Medication {dto.medication_id} not found")

        prescription = Prescription(
            user_id=dto.user_id,
            medication_id=dto.medication_id,
            dosage_value=dto.dosage_value,
            dosage_unit=dto.dosage_unit,
            schedule=dto.schedule,
            time_slots=dto.time_slots,
            instructions=dto.instructions,
            storage_location_id=dto.storage_location_id,
        )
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
