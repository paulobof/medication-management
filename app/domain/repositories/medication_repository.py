"""Repository protocol for Medication entity."""

from typing import Protocol

from app.domain.entities.medication import Medication


class MedicationRepository(Protocol):
    """Abstract repository for Medication persistence."""

    def get_by_id(self, medication_id: str) -> Medication | None: ...

    def list_all(self) -> list[Medication]: ...

    def save(self, medication: Medication) -> Medication: ...

    def delete(self, medication_id: str) -> None: ...
