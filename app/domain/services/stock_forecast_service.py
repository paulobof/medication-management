"""Domain service for stock forecasting and reorder calculations."""

from dataclasses import dataclass
from datetime import date, timedelta

from app.domain.entities.medication import Medication
from app.domain.entities.prescription import Prescription
from app.domain.entities.stock import Stock

SAFETY_MARGIN_DAYS = 1


@dataclass(frozen=True)
class StockForecast:
    """Result of a stock forecast calculation.

    Attributes:
        medication_id: UUID of the medication.
        current_quantity: Current stock level.
        daily_consumption_rate: Estimated daily consumption.
        days_until_empty: Days until stock runs out.
        reorder_date: Date by which a reorder should be placed.
        needs_reorder: Whether reorder is needed now.
    """

    medication_id: str
    current_quantity: float
    daily_consumption_rate: float
    days_until_empty: float
    reorder_date: date | None
    needs_reorder: bool


class StockForecastService:
    """Calculates stock forecasts based on prescriptions and current stock."""

    def calculate_daily_consumption(self, prescriptions: list[Prescription]) -> float:
        """Sum daily consumption across all active prescriptions for a medication."""
        return sum(p.get_daily_consumption() for p in prescriptions if p.active)

    def forecast(
        self,
        stock: Stock,
        medication: Medication,
        active_prescriptions: list[Prescription],
        today: date | None = None,
    ) -> StockForecast:
        """Calculate stock forecast for a medication.

        Args:
            stock: Current stock level.
            medication: The medication entity.
            active_prescriptions: Active prescriptions for this medication.
            today: Override date for testing (defaults to today).
        """
        today = today or date.today()
        daily_rate = self.calculate_daily_consumption(active_prescriptions)

        if daily_rate <= 0:
            return StockForecast(
                medication_id=medication.id,
                current_quantity=stock.current_quantity,
                daily_consumption_rate=0.0,
                days_until_empty=float("inf"),
                reorder_date=None,
                needs_reorder=False,
            )

        days_until_empty = stock.current_quantity / daily_rate
        lead_time = medication.delivery_lead_time_days
        reorder_days = days_until_empty - lead_time - SAFETY_MARGIN_DAYS
        reorder_date = today + timedelta(days=max(0, reorder_days))
        needs_reorder = reorder_date <= today

        return StockForecast(
            medication_id=medication.id,
            current_quantity=stock.current_quantity,
            daily_consumption_rate=daily_rate,
            days_until_empty=days_until_empty,
            reorder_date=reorder_date,
            needs_reorder=needs_reorder,
        )
