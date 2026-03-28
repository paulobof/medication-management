"""Prescription entity — who takes what medication, when, and where."""

from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4


@dataclass
class Prescription:
    """A prescription linking a user to a medication with schedule.

    Attributes:
        id: Unique identifier (UUID).
        user_id: UUID of the User who takes this medication.
        medication_id: UUID of the Medication.
        dosage_value: Numeric dosage amount (e.g., 1, 50).
        dosage_unit: Dosage unit (e.g., comprimido, mg).
        schedule: Flexible JSON schedule configuration.
        time_slots: Comma-separated times (e.g., "08:00,20:00").
        instructions: Usage instructions (e.g., "tomar em jejum").
        storage_location_id: UUID of Location where it's stored at home.
        active: Whether the prescription is active.
    """

    user_id: str
    medication_id: str
    dosage_value: float
    dosage_unit: str
    schedule: dict[str, Any] = field(default_factory=lambda: {"type": "daily"})
    time_slots: str = ""
    instructions: str = ""
    storage_location_id: str | None = None
    id: str = field(default_factory=lambda: str(uuid4()))
    active: bool = True

    def get_daily_doses(self) -> float:
        """Calculate the number of doses per day based on schedule type."""
        schedule_type = self.schedule.get("type", "daily")
        slots = [s.strip() for s in self.time_slots.split(",") if s.strip()]
        doses_per_occurrence = len(slots) if slots else 1

        if schedule_type == "daily":
            return float(doses_per_occurrence)
        elif schedule_type == "interval_hours":
            every = self.schedule.get("every", 24)
            return 24.0 / every
        elif schedule_type == "weekly":
            days = self.schedule.get("days", [])
            return doses_per_occurrence * len(days) / 7.0
        elif schedule_type == "monthly":
            days = self.schedule.get("days", [])
            return doses_per_occurrence * len(days) / 30.0
        elif schedule_type == "interval_days":
            every = self.schedule.get("every", 1)
            return doses_per_occurrence / every
        elif schedule_type == "custom":
            entries = self.schedule.get("entries", [])
            total_weekly = sum(len(e.get("times", [])) for e in entries)
            return total_weekly / 7.0

        return float(doses_per_occurrence)

    def get_daily_consumption(self) -> float:
        """Calculate daily consumption in dosage units."""
        return self.get_daily_doses() * self.dosage_value
