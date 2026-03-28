"""Medication entity — a medication in the catalog."""

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Medication:
    """A medication in the household catalog.

    Attributes:
        id: Unique identifier (UUID).
        name: Medication name (e.g., Losartana).
        description: Optional description or notes.
        default_unit: Default dosage unit (mg, ml, gotas, comprimido).
        purchase_location_id: UUID of the Location where this is purchased.
        delivery_lead_time_days: Days it takes to receive after ordering.
    """

    name: str
    default_unit: str = "comprimido"
    description: str = ""
    purchase_location_id: str | None = None
    delivery_lead_time_days: int = 0
    id: str = field(default_factory=lambda: str(uuid4()))
