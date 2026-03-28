"""Stock entity — current inventory for a medication."""

from dataclasses import dataclass, field
from datetime import date
from uuid import uuid4


@dataclass
class Stock:
    """Current stock level for a medication.

    Attributes:
        id: Unique identifier (UUID).
        medication_id: UUID of the Medication.
        current_quantity: Current quantity in stock.
        unit: Unit of measurement (comprimido, ml, etc.).
        last_purchase_date: Date of the last purchase.
        last_purchase_quantity: Quantity of the last purchase.
    """

    medication_id: str
    current_quantity: float = 0.0
    unit: str = "comprimido"
    last_purchase_date: date | None = None
    last_purchase_quantity: float = 0.0
    id: str = field(default_factory=lambda: str(uuid4()))

    def decrement(self, amount: float) -> None:
        """Decrement stock by a given amount."""
        self.current_quantity = max(0.0, self.current_quantity - amount)

    def increment(self, amount: float) -> None:
        """Increment stock by a given amount."""
        self.current_quantity += amount

    def register_purchase(self, quantity: float, purchase_date: date | None = None) -> None:
        """Register a new purchase, incrementing stock."""
        self.current_quantity += quantity
        self.last_purchase_quantity = quantity
        self.last_purchase_date = purchase_date or date.today()
