"""SQLModel table for Stock entity."""

from datetime import date
from uuid import uuid4

from sqlmodel import Field, SQLModel


class StockModel(SQLModel, table=True):
    """Persistent representation of Stock."""

    __tablename__ = "stock"

    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    medication_id: str = Field(foreign_key="medications.id", unique=True)
    current_quantity: float = 0.0
    unit: str = "comprimido"
    last_purchase_date: date | None = None
    last_purchase_quantity: float = 0.0
