"""DTOs for Stock operations."""

from datetime import date

from pydantic import BaseModel, Field


class AdjustStockDTO(BaseModel):
    """Input data for adjusting stock quantity."""

    medication_id: str
    amount: float  # positive to add, negative to subtract


class RegisterPurchaseDTO(BaseModel):
    """Input data for registering a purchase."""

    medication_id: str
    quantity: float = Field(gt=0)
    purchase_date: date | None = None


class StockOutputDTO(BaseModel):
    """Output data for stock."""

    id: str
    medication_id: str
    current_quantity: float
    unit: str
    last_purchase_date: date | None
    last_purchase_quantity: float


class StockForecastOutputDTO(BaseModel):
    """Output data for stock forecast."""

    medication_id: str
    medication_name: str
    current_quantity: float
    unit: str
    daily_consumption_rate: float
    days_until_empty: float
    reorder_date: date | None
    needs_reorder: bool
